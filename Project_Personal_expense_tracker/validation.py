def validate_amount(amount):
    try:
        amount = float(amount)
        if amount > 0:
            return True
        else:
            return False
    except:
        return False


def validate_category(category):
    try:
        category = int(category)

        if 1 <= category <= 7:
            return True
        else:
            return False

    except:
        return False


def validate_payment_mode(payment_mode):
    try:
        payment_mode = int(payment_mode)

        if 1 <= payment_mode <= 6:
            return True
        else:
            return False

    except:
        return False


def validate_description(description):
    return True