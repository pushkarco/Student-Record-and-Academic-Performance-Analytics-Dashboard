# Static Chart Exports

Run the following command to generate eight PNG charts in this folder:

```bash
python -m scripts.export_charts
```

The exporter reads `data/processed/cleaned_dataset.csv`. The prepared submission ZIP includes the exported images. The Streamlit dashboard independently regenerates charts for active filters.
