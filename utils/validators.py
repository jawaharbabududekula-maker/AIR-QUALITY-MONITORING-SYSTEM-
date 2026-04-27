def validate_aqi(aqi):
    if 0 <= aqi <= 500:
        return True
    return False