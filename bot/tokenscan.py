"""
Tokenscan API integration module for Pepe Pizza Bot.

This module handles all interactions with the tokenscan.io API to fetch
asset data and metadata for pizza cards.
"""

import asyncio
import logging
from typing import Optional, Dict, Any, Tuple
from dataclasses import dataclass

import aiohttp
from aiohttp import ClientTimeout, ClientError

from config import TOKENSCAN_BASE_URL, REQUEST_TIMEOUT, MAX_RETRIES, ERROR_MESSAGES

# Configure logging
logger = logging.getLogger(__name__)


@dataclass
class AssetData:
    """Data class representing asset information from tokenscan."""
    
    asset: str
    description_url: str
    supply: str
    image_url: Optional[str] = None
    card_number: Optional[int] = None
    series: Optional[str] = None


class TokenscanError(Exception):
    """Custom exception for tokenscan API errors."""
    pass


class TokenscanClient:
    """Client for interacting with tokenscan.io API."""
    
    def __init__(self) -> None:
        """Initialize the tokenscan client."""
        self.base_url = TOKENSCAN_BASE_URL
        self.timeout = ClientTimeout(total=REQUEST_TIMEOUT)
        self.max_retries = MAX_RETRIES
        
    async def _make_request(self, url: str, retries: int = 0) -> Optional[Dict[str, Any]]:
        """
        Make an HTTP request with retry logic.
        
        Args:
            url (str): URL to request.
            retries (int): Current retry count.
            
        Returns:
            Optional[Dict[str, Any]]: JSON response or None if failed.
            
        Raises:
            TokenscanError: If request fails after all retries.
        """
        try:
            async with aiohttp.ClientSession(timeout=self.timeout) as session:
                logger.debug(f"Making request to: {url} (retry {retries})")
                
                async with session.get(url) as response:
                    if response.status == 200:
                        data = await response.json()
                        logger.debug(f"Successful response from {url}")
                        return data
                    elif response.status == 404:
                        logger.warning(f"Asset not found (404): {url}")
                        return None
                    else:
                        logger.error(f"HTTP {response.status} from {url}")
                        if retries < self.max_retries:
                            await asyncio.sleep(2 ** retries)  # Exponential backoff
                            return await self._make_request(url, retries + 1)
                        raise TokenscanError(f"HTTP {response.status} after {retries} retries")
                        
        except ClientError as e:
            logger.error(f"Client error for {url}: {e}")
            if retries < self.max_retries:
                await asyncio.sleep(2 ** retries)
                return await self._make_request(url, retries + 1)
            raise TokenscanError(f"Client error: {e}")
        
        except asyncio.TimeoutError:
            logger.error(f"Timeout for {url}")
            if retries < self.max_retries:
                await asyncio.sleep(2 ** retries)
                return await self._make_request(url, retries + 1)
            raise TokenscanError("Request timeout")
            
        except Exception as e:
            logger.error(f"Unexpected error for {url}: {e}")
            raise TokenscanError(f"Unexpected error: {e}")
    
    async def fetch_asset_info(self, asset_name: str) -> Optional[AssetData]:
        """
        Fetch asset information from tokenscan API.
        
        Args:
            asset_name (str): Name of the asset to fetch.
            
        Returns:
            Optional[AssetData]: Asset data or None if not found.
            
        Raises:
            TokenscanError: If API request fails.
        """
        url = f"{self.base_url}/{asset_name}"
        
        try:
            data = await self._make_request(url)
            if not data:
                logger.info(f"Asset not found: {asset_name}")
                return None
            
            # Extract required fields
            asset = data.get("asset", asset_name)
            description_url = data.get("description", "")
            supply = data.get("supply", "0")
            
            if not description_url:
                logger.warning(f"No description URL for asset: {asset_name}")
                return AssetData(
                    asset=asset,
                    description_url="",
                    supply=supply
                )
            
            logger.info(f"Successfully fetched asset info for: {asset_name}")
            return AssetData(
                asset=asset,
                description_url=description_url,
                supply=supply
            )
            
        except TokenscanError:
            raise
        except Exception as e:
            logger.error(f"Error processing asset info for {asset_name}: {e}")
            raise TokenscanError(f"Error processing asset info: {e}")
    
    async def fetch_asset_metadata(self, description_url: str) -> Optional[Dict[str, Any]]:
        """
        Fetch asset metadata from the description URL.
        
        Args:
            description_url (str): URL to fetch metadata from.
            
        Returns:
            Optional[Dict[str, Any]]: Metadata dictionary or None if failed.
        """
        if not description_url:
            logger.warning("Empty description URL provided")
            return None
        
        try:
            data = await self._make_request(description_url)
            if data:
                logger.info(f"Successfully fetched metadata from: {description_url}")
            else:
                logger.warning(f"No metadata found at: {description_url}")
            return data
            
        except TokenscanError as e:
            logger.error(f"Failed to fetch metadata from {description_url}: {e}")
            return None
    
    async def get_complete_asset_data(self, asset_name: str) -> Optional[AssetData]:
        """
        Fetch complete asset data including metadata.
        
        Args:
            asset_name (str): Name of the asset to fetch.
            
        Returns:
            Optional[AssetData]: Complete asset data or None if not found.
        """
        try:
            # Fetch basic asset info
            asset_data = await self.fetch_asset_info(asset_name)
            if not asset_data:
                return None
            
            # Fetch metadata if description URL exists
            if asset_data.description_url:
                metadata = await self.fetch_asset_metadata(asset_data.description_url)
                if metadata:
                    # Extract image URL from metadata
                    image_url = metadata.get("image_large") or metadata.get("image")
                    if image_url:
                        asset_data.image_url = image_url
                        logger.debug(f"Found image URL for {asset_name}: {image_url}")
                    
                    # Extract card number and series if available
                    asset_data.card_number = metadata.get("card_number")
                    asset_data.series = metadata.get("series")
            
            logger.info(f"Complete asset data fetched for: {asset_name}")
            return asset_data
            
        except TokenscanError:
            raise
        except Exception as e:
            logger.error(f"Error fetching complete asset data for {asset_name}: {e}")
            raise TokenscanError(f"Error fetching complete asset data: {e}")


# Global tokenscan client instance
tokenscan_client = TokenscanClient()


async def get_asset_card_data(asset_name: str) -> Tuple[Optional[AssetData], Optional[str]]:
    """
    Convenience function to get asset card data with error handling.
    
    Args:
        asset_name (str): Name of the asset to fetch.
        
    Returns:
        Tuple[Optional[AssetData], Optional[str]]: Asset data and error message if any.
    """
    try:
        asset_data = await tokenscan_client.get_complete_asset_data(asset_name)
        if asset_data:
            return asset_data, None
        else:
            return None, ERROR_MESSAGES["asset_not_found"]
            
    except TokenscanError as e:
        logger.error(f"Tokenscan error for {asset_name}: {e}")
        return None, ERROR_MESSAGES["api_error"]
    
    except Exception as e:
        logger.error(f"Unexpected error for {asset_name}: {e}")
        return None, ERROR_MESSAGES["network_error"]