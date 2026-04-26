win = 0
loss = 0

def get_score():
    return win, loss

def update_wins():
    global win
    win += 1

def update_losses():
    global loss
    loss += 1