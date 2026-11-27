import pandas as po
import matplotlib.pyplot as graffer

WEATHER_DATA = po.read_csv("seattle-weather.csv")

def dates():
    # Prompt user for start and end dates they want to see
    print("Dates must be between 2012-1-1 and 2015-12-31\n")
    start = input("Please enter the start date (YYYY-MM-DD): ")
    end = input("Please enter the end date (YYYY-MM-DD): ")

    # Make a data subset consisting of all the rows between the user given start and end dates
    WEATHER_DATA["date"] = po.to_datetime(WEATHER_DATA["date"])
    display_dates = WEATHER_DATA[WEATHER_DATA["date"].between(start, end)]

    # Plot and display the data subset between the user given dates
    print(display_dates)
    display_dates.drop(columns=["date"]).plot()
    graffer.show()

def precip_type():
    # Prompt user for the type of precipitation they would like to analyze
    print("Types of Precipitation: rain, snow, drizzle, sun\n")
    to_display = input("Please enter the type of precipitation you would like to see: ")

    # Make a data subset of all the days where the user given precipitation was reported
    display_weather = WEATHER_DATA[WEATHER_DATA["weather"].str.contains(to_display, case=False, na=False)]

    # Plot and display data subset for all days where the user given precipitation was reported
    print(display_weather)
    display_weather.drop(columns=["date"]).plot()
    graffer.show()

def precip_level():
    # Prompt user to enter minimum and maximum precipitation range they want to see
    minnie = float(input("Please enter the minimum precipitation level you would like to see: "))
    mickey = float(input("Please enter the maximum precipitation level you would like to see: "))

    # Make a data subset of all days where the precipitation level falls between the user given minimum and maximum
    display_level = WEATHER_DATA[WEATHER_DATA["precipitation"].between(minnie, mickey)]

    # Plot and display subset based on precipitation levels 
    print(display_level)
    display_level.drop(columns=["date"]).plot()
    graffer.show()

def wind_speed():
    # Prompt user to enter minimum and maximum wind speed range they want to see
    minnie = float(input("Please enter the minimum wind speed you would like to see: "))
    mickey = float(input("Please enter the maximum wind speed you would like to see: "))

    # Make a data subset of all days where the wind speed falls between the user given minimum and maximum
    display_speed = WEATHER_DATA[WEATHER_DATA["wind"].between(minnie, mickey)]

    # Plot and display subset based on wind speeds
    print(display_speed)
    display_speed.drop(columns=["date"]).plot()
    graffer.show()

def max_temp():
    # Prompt user to enter high temperature days they want to see
    print("All temperatures in Celsius")
    to_display = float(input("Please enter the high temperature you would like to see: "))

    # Make a data subset of all days where the high temperature is about equal to the user given temperature
    display_temp = WEATHER_DATA[WEATHER_DATA["temp_max"].between(to_display - 0.1, to_display)]

    # Plot and display subset based on high temperature
    print(display_temp)
    display_temp.drop(columns=["date"]).plot()
    graffer.show()

def min_temp():
    # Prompt user to enter low temperature days they want to see
    print("All temperatures in Celsius")
    to_display = float(input("Please enter the low temperature you would like to see: "))

    # Make a data subset of all days where the low temperature is about equal to the user given temperature
    display_temp = WEATHER_DATA[WEATHER_DATA["temp_min"].between(to_display, to_display + 0.1)]

    # Plot and display subset based on low temperature
    print(display_temp)
    display_temp.drop(columns=["date"]).plot()
    graffer.show()

def main():
    choice = 0
    while choice != 7:
        print("Welcome to the database for the weather in Seattle!\n")
        print("Options:\n1. See weather on specific dates\n2. See by type of precipitation\n3. See by level of precipitation\n4. See by wind speed\n5. See by high temp\n6. See by low temp\n7. Quit\n")
        choice = int(input("What would you like to see(1-7)? "))
        match choice:
            case 1: 
                dates()
            case 2:
                precip_type()
            case 3:
                precip_level()
            case 4:
                wind_speed()
            case 5:
                max_temp()
            case 6:
                min_temp()
            case 7:
                pass
            case _:
                print("Please enter a number 1-7")
    print("Goodbye!")

main()