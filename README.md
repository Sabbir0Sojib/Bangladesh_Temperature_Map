# Bangladesh Temperature Map
A professional geospatial visualization tool for regional climate analysis. This project generates high-resolution temperature maps using discrete thermal bands and real-time meteorological data.

## Description
This application provides a graphical interface for analyzing temperature variations across Bangladesh. Users select a date via a GUI calendar to generate a custom atlas. The system identifies the warmest and coldest regions and labels major cities with specific readings.

### Features
- Discrete Symbology: High-contrast color classes from 0 to 50 degrees Celsius.
- Atlas Elements: Full Latitude and Longitude grids, North Arrow, and 100km Scale Bar.
- Automated Data: Integration with the Open-Meteo Global Archive.

## Preview
![Bangladesh Temperature Map](preview.png)

## Tutorial: Setup and Usage

### 1. Prerequisites
You need Python 3.8+ installed and a bangladesh.geojson file in your project folder.

### 2. Installation
Clone the repository and install the dependencies:
pip install -r requirements.txt

### 3. Running the Application
Launch the tool by running the main script:
python main.py

### 4. Generating a Map
- Use the DatePicker to select a specific historical or forecast date.
- Click "Generate Atlas" to fetch data and render the thermal surface.
- The map will display Latitude/Longitude grids and city labels automatically.

## Project Structure
- main.py: Core logic for interpolation and visualization.
- requirements.txt: Required Python libraries.
- bangladesh.geojson: Boundary data for mapping.
