import unittest

from snow_model import SnowScene


class SnowSceneTests(unittest.TestCase):
    def test_sleigh_flies_and_returns_after_a_pause(self):
        scene = SnowScene(1000, 800, count=0, seed=7)
        scene.sleigh_wait = 0
        scene.advance(0.1)
        self.assertIsNotNone(scene.sleigh)
        start = scene.sleigh.x
        scene.advance(0.1)
        self.assertGreater(scene.sleigh.x, start)
        scene.sleigh.x = scene.width + 1
        scene.advance(0.1)
        self.assertIsNone(scene.sleigh)
        self.assertTrue(25 <= scene.sleigh_wait <= 55)

    def test_decorations_off_hides_sleigh(self):
        scene = SnowScene(1000, 800, count=0, decorations=False)
        scene.sleigh_wait = 0
        scene.advance(0.1)
        self.assertIsNone(scene.sleigh)

    def test_trees_use_large_scales(self):
        scene = SnowScene(1920, 1080, seed=42)
        self.assertTrue(scene.trees)
        self.assertTrue(all(0.30 <= tree.scale <= 0.70 for tree in scene.trees))

    def test_seed_repeats_initial_scene(self):
        first = SnowScene(800, 600, seed=42)
        second = SnowScene(800, 600, seed=42)
        self.assertEqual(first.flakes, second.flakes)
        self.assertEqual(first.trees, second.trees)

    def test_advance_moves_flakes_and_wraps(self):
        scene = SnowScene(100, 100, count=1, decorations=False, seed=1)
        flake = scene.flakes[0]
        flake.y = 101 + flake.size
        scene.advance(0.05)
        self.assertLess(flake.y, 0)
        self.assertTrue(0 <= flake.x < 100)

    def test_resize_scales_positions(self):
        scene = SnowScene(100, 100, count=1, seed=2)
        old_x, old_y = scene.flakes[0].x, scene.flakes[0].y
        scene.resize(200, 300)
        self.assertAlmostEqual(scene.flakes[0].x, old_x * 2)
        self.assertAlmostEqual(scene.flakes[0].y, old_y * 3)

    def test_pause_is_capped_and_decorations_disabled(self):
        scene = SnowScene(100, 1000, count=1, decorations=False, seed=3)
        flake = scene.flakes[0]
        old_y = flake.y
        scene.advance(20)
        self.assertAlmostEqual(flake.y - old_y, flake.speed * 0.1)
        self.assertEqual(scene.trees, [])
        self.assertEqual(scene.bobbles, [])

    def test_ornaments_are_bounded(self):
        scene = SnowScene(800, 600, seed=4)
        for _ in range(1000):
            scene.advance(0.1)
            self.assertLessEqual(len(scene.bobbles), 4)


if __name__ == "__main__":
    unittest.main()
