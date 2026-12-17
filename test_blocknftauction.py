# test_blocknftauction.py
"""
Tests for BlockNFTAuction module.
"""

import unittest
from blocknftauction import BlockNFTAuction

class TestBlockNFTAuction(unittest.TestCase):
    """Test cases for BlockNFTAuction class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = BlockNFTAuction()
        self.assertIsInstance(instance, BlockNFTAuction)
        
    def test_run_method(self):
        """Test the run method."""
        instance = BlockNFTAuction()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
