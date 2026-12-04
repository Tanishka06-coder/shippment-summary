# Shipment Summary

This project reads warehouse orders from `orders.csv` and runs a Python program in your web browser. It shows the shipped revenue for each warehouse, counts cancelled and pending orders, and lets you download `summary.txt`.

## Open the page

1. Keep all five project files together in the same folder.
2. Upload the files to your GitHub repository and publish the repository with GitHub Pages using the steps in `PUBLISHING.md`.
3. Open the GitHub Pages website link.
4. Wait for Python to load, then click **Run the summary**.

For local testing, open a terminal in this folder and run:

```bash
python -m http.server 8000
```

Then visit `http://localhost:8000`.

## Change the order data

Open `orders.csv` in a text editor or spreadsheet program. Keep the column names in the first row:

`order_id,warehouse,item,quantity,unit_price,status`

Add, edit, or remove order rows. Use `Shipped`, `Pending`, or `Cancelled` for the status. Save the file as `orders.csv`, keeping it in the same folder as `index.html` and `shipment_summary.py`. Refresh the page to load the updated data.

The page runs Python in the browser with Pyodide. The downloaded summary file is created in the browser and is not automatically saved to GitHub.
