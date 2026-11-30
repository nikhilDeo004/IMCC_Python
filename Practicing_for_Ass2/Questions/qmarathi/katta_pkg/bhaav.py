bhaav = {
    "chai": 10,
    "vadapav": 20,
    "coffee": 80,
    "pizza": 250
}


def get_bhaav(item):

    if item not in bhaav:
        raise ValueError("Item not available!")

    return bhaav[item]