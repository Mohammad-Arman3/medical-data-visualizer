import unittest
from medical_data_visualizer import draw_cat_plot, draw_heat_map

class MedicalVisualizerTests(unittest.TestCase):
    def test_draw_cat_plot_returns_figure(self):
        fig = draw_cat_plot()
        # matplotlib Figure type check
        self.assertTrue(hasattr(fig, 'savefig'))

    def test_draw_heat_map_returns_figure(self):
        fig = draw_heat_map()
        self.assertTrue(hasattr(fig, 'savefig'))

if __name__ == '__main__':
    unittest.main()
