# Medical Data Visualizer

This project visualizes medical examination data using Python, Pandas, Seaborn and Matplotlib.

## Files
- `medical_data_visualizer.py` - main module containing `draw_cat_plot` and `draw_heat_map`.
- `main.py` - simple runner that saves `catplot.png` and `heatmap.png`.
- `test_module.py` - basic unit tests.

## How to use
1. Place `medical_examination.csv` (the dataset) in the same folder.
2. Install dependencies:
   ```
   pip install pandas seaborn matplotlib numpy
   ```
3. Run:
   ```
   python main.py
   ```

## Notes
- The script adds an `overweight` column, normalizes `cholesterol` and `gluc`, creates a categorical count plot and a correlation heatmap after cleaning the data.
