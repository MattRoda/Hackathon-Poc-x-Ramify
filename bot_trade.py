import math

history_a = []
history_b = []

def get_max(data):
    if not data: return 0.0
    return max(data)

def get_min(data):
    if not data: return 0.0
    return min(data)

def make_decision(epoch, *args, **kwargs):
    if len(args) == 2:
        priceA, priceB = args[0], args[1]
    elif len(args) == 1:
        price_data = args[0]
        if isinstance(price_data, dict):
            priceA = price_data.get('Asset A', 0.0)
            priceB = price_data.get('Asset B', 0.0)
        else:
            priceA = price_data
            priceB = 0.0
    else:
        return {'Asset A': 0.0, 'Asset B': 0.0, 'Cash': 1.0}
    
    history_a.append(priceA)
    history_b.append(priceB)

    WIN_HIGH_B = 7
    WIN_LOW_B = 3
    
    WIN_HIGH_A = 20
    WIN_LOW_A = 5
    
    if len(history_a) < 25:
        return {'Asset A': 0.0, 'Asset B': 0.0, 'Cash': 1.0}

    def get_channel_pos(price, history, win_high, win_low):
        past = history[:-1]
        highest = get_max(past[-win_high:])
        lowest = get_min(past[-win_low:])
        
        if highest <= lowest: return 0.0
        
        position = (price - lowest) / (highest - lowest)
        return max(0.0, min(1.0, position))

    raw_a = get_channel_pos(priceA, history_a, WIN_HIGH_A, WIN_LOW_A)
    raw_b = get_channel_pos(priceB, history_b, WIN_HIGH_B, WIN_LOW_B)
    
    signal_b = raw_b ** 0.93
    signal_a = raw_a ** 1.5
    
    weight_b = min(1.0, signal_b * 3.15)
    
    remaining_cash = 1.0 - weight_b
    weight_a = remaining_cash * min(1.0, signal_a * 1.55)
    
    weight_cash = 1.0 - weight_a - weight_b
    weight_cash = max(0.0, weight_cash)

    return {
        'Asset A': weight_a,
        'Asset B': weight_b,
        'Cash': weight_cash
    }