import random
from datetime import datetime, timedelta
from django.core.management.base import BaseCommand
from local_home.models import sensors, images, growthrecipe


class Command(BaseCommand):
    help = 'Seeds the database with mock sensor, image, and growth recipe data'

    def handle(self, *args, **options):
        self.stdout.write('Clearing existing mock data...')
        sensors.objects.all().delete()
        images.objects.all().delete()
        growthrecipe.objects.all().delete()

        self.seed_sensors()
        self.seed_images()
        self.seed_growthrecipe()

        self.stdout.write(self.style.SUCCESS('Mock data seeded successfully!'))

    def seed_sensors(self):
        """Create 10 sensor readings over 10 hours simulating a day cycle."""
        base_time = datetime(2024, 1, 15, 8, 0, 0, 0)

        # LED intensity profiles (0-100): ramp up, plateau, ramp down
        led_profiles = {
            'white':  [10, 30, 60, 80, 90, 95, 90, 70, 40, 15],
            'blue':   [5,  20, 45, 60, 70, 75, 65, 50, 25, 10],
            'green':  [8,  25, 50, 65, 75, 80, 70, 55, 30, 12],
            'red1':   [15, 35, 65, 85, 95, 100, 95, 75, 45, 20],
            'red2':   [12, 30, 60, 80, 90, 95, 85, 70, 40, 18],
            'farred': [0,  5,  15, 25, 30, 35, 30, 20, 10, 0],
        }

        for i in range(10):
            ts = base_time + timedelta(hours=i)
            timestamp_str = ts.strftime('%Y-%m-%d %H:%M:%S.%f')

            actuators = {
                "led": {
                    "white":  {"channel": 10, "ispresent": 1, "wavelength": 4500, "current": -1, "state": 1, "value": led_profiles['white'][i]},
                    "blue":   {"channel": 12, "ispresent": 1, "wavelength": 420,  "current": -1, "state": 1, "value": led_profiles['blue'][i]},
                    "green":  {"channel": 11, "ispresent": 1, "wavelength": 510,  "current": -1, "state": 1, "value": led_profiles['green'][i]},
                    "red1":   {"channel": 13, "ispresent": 1, "wavelength": 650,  "current": -1, "state": 1, "value": led_profiles['red1'][i]},
                    "red2":   {"channel": 14, "ispresent": 1, "wavelength": 650,  "current": -1, "state": 1, "value": led_profiles['red2'][i]},
                    "farred": {"channel": 15, "ispresent": 1, "wavelength": 720,  "current": -1, "state": 1, "value": led_profiles['farred'][i]},
                },
                "ventilatorfans": {
                    "front": {"channel": 7, "ispresent": 1, "current": -1, "state": 1, "value": 100, "period_on": 50, "period_off": 100},
                    "back":  {"channel": 8, "ispresent": 1, "current": -1, "state": 1, "value": 100, "period_on": 50, "period_off": 100},
                    "led":   {"channel": 9, "ispresent": 1, "current": -1, "state": 1, "value": 100, "period_on": 50, "period_off": 100},
                },
                "airpump":    {"channel": -1, "ispresent": 1, "current": -1, "state": 1, "value": 100, "period_on": 50, "period_off": 100},
                "humidifier": {"channel": -1, "ispresent": 1, "current": -1, "state": 1, "value": 100, "period_on": 50, "period_off": 100},
                "peltier":    {"channel": -1, "ispresent": 1, "current": -1, "state": 1, "value": 100, "period_on": 50, "period_off": 100},
                "peltierfan": {"channel": -1, "ispresent": 1, "current": -1, "state": 1, "value": 100, "period_on": 50, "period_off": 100},
            }

            sensor_data = {
                "temperature": {
                    "air":   {"ispresent": 1, "state": 1, "value": round(20 + random.uniform(-1, 3), 1), "targetvalue": 22, "targetrange": {"min": 18, "max": 26}, "current": 12},
                    "water": {"ispresent": 1, "state": 1, "value": round(19 + random.uniform(-0.5, 1), 1), "targetvalue": 20, "targetrange": {"min": 18, "max": 22}, "current": 12},
                },
                "humidity":   {"ispresent": 1, "state": 1, "value": round(55 + random.uniform(-5, 10), 1), "targetvalue": 60, "targetrange": {"min": 50, "max": 70}, "current": 12},
                "waterlevel": {"ispresent": 1, "state": 1, "value": round(70 + random.uniform(-10, 5), 1), "targetvalue": 75, "targetrange": {"min": 60, "max": 90}, "current": 12},
            }

            metadata = {
                "serialnumber": "4522415DF52",
                "timestamp": timestamp_str,
                "model": "beta02",
                "timezone": "GMT+2",
                "software_version": "3.0.1",
            }

            system = {
                "log":    {"message": "Sensor reading recorded", "flag": 1},
                "action": {"message": "Next reading in 1 hour", "flag": 0},
            }

            sensors.objects.create(
                actuators=actuators,
                sensors=sensor_data,
                metadata=metadata,
                system=system,
            )

        self.stdout.write(f'  Created 10 sensor records')

    def seed_images(self):
        """Create 2 multispectral image records with 5x5 pixel matrices."""
        for idx in range(2):
            ts = datetime(2024, 1, 15, 10 + idx * 3, 0, 0, 0)
            timestamp_str = ts.strftime('%Y-%m-%d %H:%M:%S.%f')

            data = {
                "red":   {"matrix": [[random.randint(50, 255) for _ in range(5)] for _ in range(5)]},
                "green": {"matrix": [[random.randint(80, 220) for _ in range(5)] for _ in range(5)]},
                "blue":  {"matrix": [[random.randint(20, 180) for _ in range(5)] for _ in range(5)]},
            }

            metadata = {
                "growthcycle_id": "MockTrial01",
                "serialnumber": "4522415DF52",
                "timestamp": timestamp_str,
                "camera_model": "RasPi Camera",
                "lens_model": "RasPi Lens 5mm",
            }

            images.objects.create(data=data, metadata=metadata)

        self.stdout.write(f'  Created 2 image records')

    def seed_growthrecipe(self):
        """Create 1 growth recipe with 6 timestamps (3 days, day/night)."""
        timestamps = {}

        for day in range(10, 13):  # Sept 10, 11, 12
            # Day phase (09:00)
            day_key = f"{day}.09.2021 09:00"
            timestamps[day_key] = {
                "isexecuted": 0,
                "sensors": {
                    "temperature": {
                        "air":   {"targetvalue": 22, "targetrange": {"max": 24, "min": 15}},
                        "water": {"targetvalue": 20, "targetrange": {"max": 22, "min": 18}},
                    },
                    "humidity":     {"targetvalue": 60, "targetrange": {"max": 70, "min": 50}},
                    "soilmoisture": {"targetvalue": 20, "targetrange": {"max": 30, "min": 10}},
                    "waterlevel":   {"targetvalue": 75, "targetrange": {"max": 90, "min": 60}},
                },
                "actuators": {
                    "led": {
                        "blue":   {"targetvalue": 50},
                        "green":  {"targetvalue": 40},
                        "red":    {"targetvalue": 70},
                        "farred": {"targetvalue": 0},
                    }
                },
            }

            # Night phase (21:00)
            night_key = f"{day}.09.2021 21:00"
            timestamps[night_key] = {
                "isexecuted": 0,
                "sensors": {
                    "temperature": {
                        "air":   {"targetvalue": 18, "targetrange": {"max": 20, "min": 16}},
                        "water": {"targetvalue": 18, "targetrange": {"max": 20, "min": 16}},
                    },
                    "humidity":     {"targetvalue": 90, "targetrange": {"max": 100, "min": 80}},
                    "soilmoisture": {"targetvalue": 20, "targetrange": {"max": 30, "min": 10}},
                    "waterlevel":   {"targetvalue": 75, "targetrange": {"max": 90, "min": 60}},
                },
                "actuators": {
                    "led": {
                        "blue":   {"targetvalue": 0},
                        "green":  {"targetvalue": 0},
                        "red":    {"targetvalue": 0},
                        "farred": {"targetvalue": 0},
                    }
                },
            }

        growthrecipe.objects.create(isactive=True, timestamps=timestamps)
        self.stdout.write(f'  Created 1 growth recipe with 6 timestamps')
