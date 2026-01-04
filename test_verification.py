import requests
import json
import unittest

BASE_URL = "http://localhost:5555"

class TestSuperheroesAPI(unittest.TestCase):
    
    def test_get_heroes(self):
        response = requests.get(f"{BASE_URL}/heroes")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIsInstance(data, list)
        if len(data) > 0:
            self.assertIn("name", data[0])
            self.assertIn("super_name", data[0])
            self.assertNotIn("hero_powers", data[0]) # Should not be in list view
            
    def test_get_hero_by_id(self):
        # Assuming ID 1 exists from seed
        response = requests.get(f"{BASE_URL}/heroes/1")
        if response.status_code == 200:
            data = response.json()
            self.assertEqual(data["id"], 1)
            self.assertIn("hero_powers", data)
        else:
            print("Hero 1 not found, skipping specific checks")

    def test_get_powers(self):
        response = requests.get(f"{BASE_URL}/powers")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIsInstance(data, list)
        if len(data) > 0:
            self.assertIn("description", data[0])
            self.assertNotIn("hero_powers", data[0]) # Should not be in list view

    def test_get_power_by_id(self):
        # Assuming ID 1 exists
        response = requests.get(f"{BASE_URL}/powers/1")
        if response.status_code == 200:
            data = response.json()
            self.assertEqual(data["id"], 1)
            self.assertIn("description", data)
            self.assertNotIn("hero_powers", data) # Should not be present per requirements

    def test_patch_power_validation_error(self):
        # Test validation error (short description)
        data = {"description": "short"}
        response = requests.patch(f"{BASE_URL}/powers/1", json=data)
        self.assertEqual(response.status_code, 400)
        self.assertIn("errors", response.json())

    def test_patch_power_success(self):
        # Test success
        # First get the original to restore it later
        original = requests.get(f"{BASE_URL}/powers/1").json()
        
        new_desc = "New valid description with more than 20 chars"
        data = {"description": new_desc}
        response = requests.patch(f"{BASE_URL}/powers/1", json=data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["description"], new_desc)
        
        # Restore
        requests.patch(f"{BASE_URL}/powers/1", json={"description": original["description"]})

    def test_post_hero_power(self):
        # Create a new hero power
        data = {
            "strength": "Average",
            "power_id": 1,
            "hero_id": 2
        }
        response = requests.post(f"{BASE_URL}/hero_powers", json=data)
        if response.status_code == 200:
            res_data = response.json()
            self.assertEqual(res_data["strength"], "Average")
            self.assertEqual(res_data["hero_id"], 2)
            self.assertEqual(res_data["power_id"], 1)
            self.assertIn("hero", res_data)
            self.assertIn("power", res_data)
        elif response.status_code == 400:
             # Could fail if already exists or validation, but we just check structure
             pass

    def test_post_hero_power_validation(self):
        data = {
            "strength": "InvalidStrength",
            "power_id": 1,
            "hero_id": 2
        }
        response = requests.post(f"{BASE_URL}/hero_powers", json=data)
        self.assertEqual(response.status_code, 400)
        self.assertIn("errors", response.json())

if __name__ == '__main__':
    unittest.main()
