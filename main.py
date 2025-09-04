import tkinter as tk
import psutil
import wmi
import time

class SystemMonitor:
    def __init__(self, master):
        self.master = master
        master.title("Мониторинг системы")
        master.configure(bg="black")

        text_font = ("Helvetica", 16)

        self.cpu_temp_label_text = tk.Label(master, text="Температура ЦП:",
                                             font=text_font, fg="red", bg="black")
        self.cpu_temp_label_text.pack(pady=20)

        self.cpu_temp_value_label = tk.Label(master, text="- °C",
                                              font=text_font, fg="orange", bg="black")
        self.cpu_temp_value_label.pack()

        self.fan_speed_label_text = tk.Label(master, text="Скорость вентилятора:",
                                              font=text_font, fg="red", bg="black")
        self.fan_speed_label_text.pack(pady=20)

        self.fan_speed_value_label = tk.Label(master, text="- RPM",
                                              font=text_font, fg="green", bg="black")
        self.fan_speed_value_label.pack()

        self.wmi_obj = wmi.WMI()
        self.master.after(1000, self.update_data)

    def get_cpu_temperature(self):
        try:
            sensors = self.wmi_obj.Sensor()
            for sensor in sensors:
                if "Temperature" in sensor.Name and "CPU" in sensor.Name:
                    temp_celsius = sensor.CurrentReading - 273.15
                    return round(temp_celsius, 1)
            return None

        except Exception as e:
            print(f"Ошибка получения температуры ЦП: {e}")
            return None

    def get_fan_speed(self):
        try:
            fans = self.wmi_obj.Win32_Fan()
            for fan in fans:
                if fan.CurrentSpeed is not None:
                    return fan.CurrentSpeed
            return None
        except Exception as e:
            print(f"Ошибка получения скорости вентилятора: {e}")
            return None

    def update_data(self):
        cpu_temp = self.get_cpu_temperature()
        fan_speed = self.get_fan_speed()

        if cpu_temp is not None:
            self.cpu_temp_value_label.config(text=f"{cpu_temp} °C")
        else:
            self.cpu_temp_value_label.config(text="Неизвестно")

        if fan_speed is not None:
            self.fan_speed_value_label.config(text=f"{fan_speed} RPM")
        else:
            self.fan_speed_value_label.config(text="Неизвестно")

        self.master.after(1000, self.update_data)

root = tk.Tk()
monitor = SystemMonitor(root)
root.mainloop()