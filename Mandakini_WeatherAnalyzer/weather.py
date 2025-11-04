import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import tkinter as tk
class WeatherAnalyzer:
    def __init__(self, filepath):
        self.filepath = r"C:\Users\Mandakini\OneDrive\statistcs\traffic\weather_data.csv"
        self.data = pd.read_csv(filepath)
    def basic_info(self):
        """Return summary statistics of the dataset."""
        return self.data.describe()
    def avg_temperature(self):
        return np.mean(self.data['Temperature'])

    def avg_humidity(self):
        return np.mean(self.data['Humidity'])

    def avg_rainfall(self):
        return np.mean(self.data['Rainfall'])

    def save_summary(self, output_file="weather_report.txt"):
        """Save analysis results to a text file using file handling."""
        with open(output_file, "w") as file:
            file.write("WEATHER REPORT \n")
            file.write(f"Source File: {self.filepath}\n\n")
            file.write("Basic Statistical Information:\n")
            file.write(str(self.data.describe()))
            file.write("\n\nAverage Values:\n")
            file.write(f"Average Temperature: {self.avg_temperature():.2f} °C\n")
            file.write(f"Average Humidity: {self.avg_humidity():.2f} %\n")
            file.write(f"Average Rainfall: {self.avg_rainfall():.2f} mm\n")
            file.write("\nReport generated successfully.\n")
    def show_trend(self):
        """Display a line plot showing temperature, humidity, and rainfall trends."""
        plt.figure(figsize=(8,5))
        plt.plot(self.data['Date'], self.data['Temperature'], marker='o', label='Temperature (°C)')
        plt.plot(self.data['Date'], self.data['Humidity'], marker='s', label='Humidity (%)')
        plt.plot(self.data['Date'], self.data['Rainfall'], marker='^', label='Rainfall (mm)')
        plt.xlabel("Date")
        plt.ylabel("Values")
        plt.title("Weather Trend Over Time")
        plt.legend()
        plt.grid(True)
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
class WeatherApp:
    def __init__(self, master):
        self.master = master
        master.title("Weather Trend Analyzer")
        master.geometry("400x350")

        self.label = tk.Label(master, text="Weather Trend Analyzer", font=("Arial", 16, "bold"))
        self.label.pack(pady=10)
        self.filepath = "weather_data.csv"
        self.analyzer = WeatherAnalyzer(self.filepath)

        self.info_btn = tk.Button(master, text="Show Basic Info", command=self.show_info)
        self.info_btn.pack(pady=10)

        self.save_btn = tk.Button(master, text="Save Report to File", command=self.save_report)
        self.save_btn.pack(pady=10)

        self.trend_btn = tk.Button(master, text="Show Weather Trend", command=self.show_trend)
        self.trend_btn.pack(pady=10)

        self.exit_btn = tk.Button(master, text="Exit", command=master.quit)
        self.exit_btn.pack(pady=10)

    def show_info(self):
        print("\n=== Weather Data Summary ===")
        print(self.analyzer.basic_info())

    def save_report(self):
        print("\nSaving weather analysis report to 'weather_report.txt' ...")
        self.analyzer.save_summary()
        print("Report saved successfully")

    def show_trend(self):
        self.analyzer.show_trend()
root = tk.Tk()
app = WeatherApp(root)
root.mainloop()
