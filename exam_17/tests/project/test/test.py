from project.gallery import Gallery
from unittest import TestCase, main

class GalleryTest(TestCase):
    def test_gallery_name_raise(self):
        with self.assertRaises(ValueError) as e:
            Gallery("Test_","Burgas",100.5, True)
        self.assertEqual("Gallery name can contain letters and digits only!", str(e.exception))


    def test_city_name_raise(self):
        with self.assertRaises(ValueError) as e:
            Gallery("Test","1Burgas",100.5, True)
        self.assertEqual("City name must start with a letter!", str(e.exception))

    def test_city_name_empty_string_raise(self):
        with self.assertRaises(ValueError) as e:
            Gallery("Test","",100.5, True)
        self.assertEqual("City name must start with a letter!", str(e.exception))


    def test_area_less_sq_m_raise(self):
        with self.assertRaises(ValueError) as e:
            Gallery("Test","Burgas",-1, True)
        self.assertEqual("Gallery area must be a positive number!", str(e.exception))


    def test_area_eq_zero_m_raise(self):
        with self.assertRaises(ValueError) as e:
            Gallery("Test","Burgas",0, True)
        self.assertEqual("Gallery area must be a positive number!", str(e.exception))


    def test_init(self):
        gallery =  Gallery("Test","Burgas",100.5, True)
        self.assertEqual("Test", gallery.gallery_name)
        self.assertEqual("Burgas",gallery.city)
        self.assertEqual(100.5, gallery.area_sq_m)
        self.assertTrue(gallery.open_to_public)
        self.assertEqual({}, gallery.exhibitions)

    def test_init_without_param_open_to_public(self):
        gallery =  Gallery("Test","Burgas",100.5)
        self.assertEqual("Test", gallery.gallery_name)
        self.assertEqual("Burgas",gallery.city)
        self.assertEqual(100.5, gallery.area_sq_m)
        self.assertTrue(gallery.open_to_public)
        self.assertEqual({}, gallery.exhibitions)

    def test_init_without_param_open_to_public_is_false(self):
        gallery =  Gallery("Test","Burgas",100.5, False)
        self.assertEqual("Test", gallery.gallery_name)
        self.assertEqual("Burgas",gallery.city)
        self.assertEqual(100.5, gallery.area_sq_m)
        self.assertFalse(gallery.open_to_public)
        self.assertEqual({}, gallery.exhibitions)

    def test_add_exhibition_name_exist(self):
        gallery = Gallery("Test", "Burgas", 100.5, True)
        gallery.exhibitions = {"Modern Art": 2025}
        result = gallery.add_exhibition("Modern Art",2025)
        self.assertEqual('Exhibition "Modern Art" already exists.',result)
        self.assertEqual({"Modern Art": 2025}, gallery.exhibitions)

    def test_add_exhibition_name_valid(self):
        gallery = Gallery("Test", "Burgas", 100.5, True)
        result = gallery.add_exhibition("Modern Art",2025)
        self.assertEqual('Exhibition "Modern Art" added for the year 2025.',result)
        self.assertEqual({"Modern Art": 2025}, gallery.exhibitions)

    def test_remove_exhibition_name_does_not_exist(self):
        gallery = Gallery("Test", "Burgas", 100.5, True)
        gallery.exhibitions = {"Modern Art": 2025}
        result = gallery.remove_exhibition("Da Vinci")
        self.assertEqual('Exhibition "Da Vinci" not found.', result)
        self.assertEqual({"Modern Art": 2025},gallery.exhibitions)


    def test_remove_exhibition_name_exist(self):
        gallery = Gallery("Test", "Burgas", 100.5, True)
        gallery.exhibitions = {"Modern Art": 2025, "Da Vinci": 2023}
        result = gallery.remove_exhibition("Da Vinci")
        self.assertEqual('Exhibition "Da Vinci" removed.', result)
        self.assertEqual({"Modern Art": 2025},gallery.exhibitions)


    def test_list_exhibitions(self):
        gallery = Gallery("Test", "Burgas", 100.5, False)
        result = gallery.list_exhibitions()
        self.assertEqual('Gallery Test is currently closed for public! Check for updates later on.',result)

    def test_list_exhibitions_valid(self):
        gallery = Gallery("Test", "Burgas", 100.5, True)
        gallery.exhibitions ={"Modern Art": 2025, "Da Vinci": 2023}
        result = gallery.list_exhibitions()
        self.assertEqual("Modern Art: 2025\nDa Vinci: 2023",result)


if __name__=="__main__":
    main()