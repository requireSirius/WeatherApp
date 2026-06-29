import sys
from hashlib import algorithms_available

import requests
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel,
                             QLineEdit, QPushButton, QVBoxLayout)
from PyQt5.QtCore import Qt


class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()
        self.city_label = QLabel("Enter city name: ", self)
        self.city_input = QLineEdit(self)
        self.get_weather_button = QPushButton("Get weather", self)
        self.temperature_label = QLabel(self)
        self.description_label = QLabel(self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Weather App")

        vbox = QVBoxLayout()
        vbox.addWidget(self.city_label, alignment=Qt.AlignCenter)
        vbox.addWidget(self.city_input, alignment=Qt.AlignCenter)
        vbox.addWidget(self.get_weather_button, alignment=Qt.AlignCenter)
        vbox.addWidget(self.temperature_label, alignment=Qt.AlignCenter)
        vbox.addWidget(self.description_label, alignment=Qt.AlignCenter)

        self.setLayout(vbox)

        self.city_label.setObjectName('city_label')
        self.city_input.setObjectName('city_input')
        self.get_weather_button.setObjectName('get_weather_button')
        self.temperature_label.setObjectName('temperature_label')
        self.description_label.setObjectName('description_label')

        self.setStyleSheet("""
            QLabel, QPushButton{
                font-family: calibri;
            }
            
            QLabel#city_label{
                font-size: 40px;
                font-style: italic;
            }
            
            QLabel#description_label{
                font-size: 40px;
            }
                    
            QLineEdit#city_input{
                font-size: 40px;
            }
            
            QPushButton#get_weather_button{
                font-size: 30px;
                font-weight: bold;
            }
            
            QLabel#temperature_label{
                font-size: 75px;
            }
        """)

        self.get_weather_button.clicked.connect(self.get_weather)

    def get_weather(self):
        api_key = "4f9254369e536ee14670db4d864c0a24"
        city = self.city_input.text()
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"

        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()

            if data["cod"] == 200:
                self.display_weather(data)

        except requests.exceptions.HTTPError as http_err:
            match response.status_code:
                case 400:
                    print("Bad Request")
                case 401:
                    print("Unauthorized")
                case 403:
                    print("Forbidden")
                case 404:
                    print("City Not Found")
                case 500:
                    print("Internal Server Error")
                case 502:
                    print("Bad Gateway")
                case 503:
                    print("Service Unavailable")
                case 504:
                    print("Gateway Timeout")
                case _:
                    print(f"{http_err}")

        except requests.exceptions.ConnectionError:
            print("Connection Error")
        except requests.exceptions.Timeout:
            print("Timeout Error")
        except requests.exceptions.TooManyRedirects:
            print("Too Many Redirects")
        except requests.exceptions.RequestException as req_err:
            print(f"Request Error:\n {req_err}")

    def display_weather(self, data):
        temperature_k = data["main"]["temp"]
        temperature_c = temperature_k - 273.15
        weather_description = data["weather"][0]["description"]

        self.temperature_label.setText(f"{temperature_c:.0f}°C")
        self.description_label.setText(weather_description)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    weather_app = WeatherApp()
    weather_app.show()
    sys.exit(app.exec_())
