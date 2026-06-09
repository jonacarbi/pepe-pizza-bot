"""
Asset management module for Pepe Pizza Bot.

This module contains the asset list and helper functions for managing
and selecting pizza card assets.
"""

import random
import logging
from typing import List, Optional, Dict, Any

# Configure logging
logger = logging.getLogger(__name__)

# Supported Pizza Card Assets
PIZZA_ASSETS: List[str] = [
    "RAREPIZZA",
    "PIZZAGUMP", 
    "LORDKEKPZ",
    "YUMMYPIZZA",
    "PEPEZZAIOLO",
    "HOMERPIZZA",
    "PEPIZZA",
    "PIZZALOVE",
    "PEPAPIZZA",
    "BIGSLICE",
    "PIZZAONMUSK",
    "PEPIZZOVEN",
    "PIZZADREAMS",
    "PIZZAMAN",
    "PIZZAGENIE",
    "PEPESPIZZA",
    "PIZZAGANGSTA",
    "PIZZAMACHINE",
    "HOMEPIZZA",
    "LISAPIZZA",
    "PIZZANGELO",
    "PEPERONIPIZZA",
    "BABYPIZZA",
    "KANEPIZZA",
    "MARTABAK",
    "PIZZATLAS",
    "MARGHERIPEPE",
    "BLANKPIZZA",
    "PEPEPIZZART",
    "WILDPEPIZZA",
    "ELONPIZZA",
    "JDOGPIZZA",
    "FRESHPIZZA",
    "SIMBUTPEZZA",
    "HOTNREADY"
]

# Asset metadata cache for card numbers and series info
ASSET_METADATA: Dict[str, Dict[str, Any]] = {
    "RAREPIZZA": {"artist": "Jona Carbi", "card_number": 1, "series": "Series 1"},
    "PIZZAGUMP": {"artist": "Rawman", "card_number": 2, "series": "Series 1"},
    "LORDKEKPZ": {"artist": "SiLK", "card_number": 3, "series": "Series 1"},
    "YUMMYPIZZA": {"artist": "Dave", "card_number": 4, "series": "Series 1"},
    "PEPEZZAIOLO": {"artist": "Jahair", "card_number": 5, "series": "Series 1"},
    "HOMERPIZZA": {"artist": "Jona Carbi", "card_number": 6, "series": "Series 1"},
    "PEPIZZA": {"artist": "SiLK", "card_number": 7, "series": "Series 1"},
    "PIZZALOVE": {"artist": "Dave", "card_number": 8, "series": "Series 1"},
    "PEPAPIZZA": {"artist": "Whoisit", "card_number": 9, "series": "Series 1"},
    "BIGSLICE": {"artist": "Dantheman", "card_number": 10, "series": "Series 1"},
    "PIZZAONMUSK": {"artist": "Jona Carbi", "card_number": 11, "series": "Series 1"},
    "PEPIZZOVEN": {"artist": "Dany", "card_number": 12, "series": "Series 1"},
    "PIZZADREAMS": {"artist": "Mort", "card_number": 13, "series": "Series 1"},
    "PIZZAMAN": {"artist": "Tizar Berandalan", "card_number": 14, "series": "Series 1"},
    "PIZZAGENIE": {"artist": "CEFFIE", "card_number": 15, "series": "Series 1"},
    "PEPESPIZZA": {"artist": "DOGE-STYLE", "card_number": 16, "series": "Series 1"},
    "PIZZAGANGSTA": {"artist": "Hilman", "card_number": 17, "series": "Series 1"},
    "PIZZAMACHINE": {"artist": "MR Roy", "card_number": 18, "series": "Series 1"},
    "HOMEPIZZA": {"artist": "DOGE-STYLE", "card_number": 19, "series": "Series 1"},
    "LISAPIZZA": {"artist": "ROBENIRA", "card_number": 20, "series": "Series 1"},
    "PIZZANGELO": {"artist": "Rawman", "card_number": 21, "series": "Series 1"},
    "PEPERONIPIZZA": {"artist": "Ndro Duology", "card_number": 22, "series": "Series 1"},
    "BABYPIZZA": {"artist": "KAWABANGGA F", "card_number": 23, "series": "Series 1"},
    "KANEPIZZA": {"artist": "Kane Mayfield", "card_number": 24, "series": "Series 1"},
    "MARTABAK": {"artist": "mad.gtx", "card_number": 25, "series": "Series 1"},
    "PIZZATLAS": {"artist": "OKIDO", "card_number": 26, "series": "Series 1"},
    "MARGHERIPEPE": {"artist": "TKY", "card_number": 27, "series": "Series 1"},
    "BLANKPIZZA": {"artist": "Jona Carbi", "card_number": 28, "series": "Series 1"},
    "PEPEPIZZART": {"artist": "TKY", "card_number": 29, "series": "Series 1"},
    "WILDPEPIZZA": {"artist": "Pepe Capitol", "card_number": 30, "series": "Series 1"},
    "ELONPIZZA": {"artist": "Jona Carbi & Lord Glen", "card_number": 31, "series": "Series 1"},
    "JDOGPIZZA": {"artist": "Lord Glen & Jona Carbi", "card_number": 32, "series": "Series 1"},
    "FRESHPIZZA": {"artist": "RANDYBRIGS", "card_number": 33, "series": "Series 1"},
    "SIMBUTPEZZA": {"artist": "pinkthingsco", "card_number": 34, "series": "Series 1"},
    "HOTNREADY": {"artist": "madethispepe", "card_number": 35, "series": "Series 1"}
}


class AssetManager:
    """Manages pizza card assets and provides selection functionality."""
    
    def __init__(self) -> None:
        """Initialize the asset manager."""
        self._assets = PIZZA_ASSETS.copy()
        logger.info(f"AssetManager initialized with {len(self._assets)} assets")
    
    def get_random_asset(self) -> str:
        """
        Get a random asset from the available pizza cards.
        
        Returns:
            str: Random asset name from the available list.
            
        Raises:
            ValueError: If no assets are available.
        """
        if not self._assets:
            raise ValueError("No assets available")
        
        asset = random.choice(self._assets)
        logger.info(f"Selected random asset: {asset}")
        return asset
    
    def is_valid_asset(self, asset_name: str) -> bool:
        """
        Check if an asset name is valid and available.
        
        Args:
            asset_name (str): Asset name to validate.
            
        Returns:
            bool: True if asset is valid, False otherwise.
        """
        # Convert to uppercase for case-insensitive comparison
        normalized_name = asset_name.upper().strip()
        is_valid = normalized_name in self._assets
        
        logger.debug(f"Asset validation for '{asset_name}': {is_valid}")
        return is_valid
    
    def normalize_asset_name(self, asset_name: str) -> str:
        """
        Normalize asset name to match the format in our list.
        
        Args:
            asset_name (str): Raw asset name from user input.
            
        Returns:
            str: Normalized asset name.
        """
        return asset_name.upper().strip()
    
    def get_asset_list(self) -> List[str]:
        """
        Get the complete list of available assets.
        
        Returns:
            List[str]: List of all available asset names.
        """
        return self._assets.copy()
    
    def get_asset_count(self) -> int:
        """
        Get the total number of available assets.
        
        Returns:
            int: Number of available assets.
        """
        return len(self._assets)
    
    def add_asset(self, asset_name: str) -> bool:
        """
        Add a new asset to the list.
        
        Args:
            asset_name (str): Asset name to add.
            
        Returns:
            bool: True if asset was added, False if it already exists.
        """
        normalized_name = self.normalize_asset_name(asset_name)
        
        if normalized_name not in self._assets:
            self._assets.append(normalized_name)
            logger.info(f"Added new asset: {normalized_name}")
            return True
        
        logger.warning(f"Asset already exists: {normalized_name}")
        return False
    
    def remove_asset(self, asset_name: str) -> bool:
        """
        Remove an asset from the list.
        
        Args:
            asset_name (str): Asset name to remove.
            
        Returns:
            bool: True if asset was removed, False if it didn't exist.
        """
        normalized_name = self.normalize_asset_name(asset_name)
        
        if normalized_name in self._assets:
            self._assets.remove(normalized_name)
            logger.info(f"Removed asset: {normalized_name}")
            return True
        
        logger.warning(f"Asset not found for removal: {normalized_name}")
        return False
    
    def search_assets(self, query: str) -> List[str]:
        """
        Search for assets containing the query string.
        
        Args:
            query (str): Search query.
            
        Returns:
            List[str]: List of matching asset names.
        """
        query_upper = query.upper().strip()
        matches = [asset for asset in self._assets if query_upper in asset]
        
        logger.debug(f"Asset search for '{query}' found {len(matches)} matches")
        return matches
    
    def get_asset_metadata(self, asset_name: str) -> Optional[Dict[str, Any]]:
        """
        Get hardcoded metadata for a specific asset.
        
        Args:
            asset_name (str): Asset name to get metadata for.
            
        Returns:
            Optional[Dict[str, Any]]: Asset metadata or None if not found.
        """
        normalized_name = self.normalize_asset_name(asset_name)
        metadata = ASSET_METADATA.get(normalized_name)
        
        if metadata:
            logger.debug(f"Found hardcoded metadata for: {normalized_name}")
        else:
            logger.debug(f"No hardcoded metadata for: {normalized_name}")
            
        return metadata


# Global asset manager instance
asset_manager = AssetManager()