def get_user_input():
    user_input = input("Enter monthly rainfall values (12 numbers separated by space): ")
    return user_input


def validate_data(user_input):
    try:
        parts = user_input.split()
        
        if len(parts) != 12:
            print(f"Error: entered {len(parts)} numbers, need 12")
            return None
        
        rainfall_values = []
        for part in parts:
            try:
                value = float(part)
                if value < 0:
                    print("Error: rainfall values cannot be negative")
                    return None
                rainfall_values.append(value)
            except ValueError:
                print(f"Error: '{part}' is not a number")
                return None
        
        return rainfall_values
    
    except Exception as e:
        print(f"Error processing data: {e}")
        return None


def calculate_statistics(rainfall_values):
    months = [
        'January', 'February', 'March', 'April', 'May', 'June',
        'July', 'August', 'September', 'October', 'November', 'December'
    ]
    
    total_rainfall = sum(rainfall_values)
    average_rainfall = total_rainfall / 12
    
    max_rainfall = max(rainfall_values)
    max_month_index = rainfall_values.index(max_rainfall)
    max_month_name = months[max_month_index]
    
    min_rainfall = min(rainfall_values)
    min_month_index = rainfall_values.index(min_rainfall)
    min_month_name = months[min_month_index]
    
    result = (
        total_rainfall,
        average_rainfall,
        (max_rainfall, max_month_name),
        (min_rainfall, min_month_name)
    )
    
    return result


def display_results(statistics):
    total, average, (max_val, max_month), (min_val, min_month) = statistics
    
    print("\n=== Results ===")
    print(f"Total rainfall: {total} mm")
    print(f"Average rainfall: {average} mm")
    print(f"Maximum: {max_val} mm in {max_month}")
    print(f"Minimum: {min_val} mm in {min_month}")
    print(f"\nAs tuple: {statistics}")


def main():
    info = get_user_input()
    rainfall_data = validate_data(info)
    
    if rainfall_data is not None:
        result = calculate_statistics(rainfall_data)
        display_results(result)


if __name__ == "__main__":
    main()
