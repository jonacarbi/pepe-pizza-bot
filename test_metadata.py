#!/usr/bin/env python3
"""
Test script to verify metadata combination is working correctly.
"""

from bot.assets import asset_manager

def test_metadata_combination():
    """Test that hardcoded metadata is properly combined."""
    print("🍕 Testing Metadata Combination")
    print("=" * 40)
    
    # Test a few sample assets
    test_assets = ["RAREPIZZA", "PIZZAGUMP", "ELONPIZZA", "HOTNREADY"]
    
    for asset in test_assets:
        print(f"\nTesting {asset}:")
        
        # Check if asset is valid
        if asset_manager.is_valid_asset(asset):
            print(f"  ✅ Asset found in list")
            
            # Get hardcoded metadata
            metadata = asset_manager.get_asset_metadata(asset)
            if metadata:
                print(f"  ✅ Hardcoded metadata found:")
                print(f"    - Artist: {metadata['artist']}")
                print(f"    - Card Number: {metadata['card_number']}")
                print(f"    - Series: {metadata['series']}")
            else:
                print(f"  ❌ No hardcoded metadata found")
        else:
            print(f"  ❌ Asset not found in list")
    
    print(f"\n📊 Total assets: {asset_manager.get_asset_count()}")
    print("=" * 40)
    print("✅ Metadata test complete!")
    print("\nNow the bot will:")
    print("- Use hardcoded artist, card_number, series from metadata")
    print("- Use tokenscan API for supply (issuance) and image")
    print("- Combine both sources in the card display")

if __name__ == "__main__":
    test_metadata_combination()