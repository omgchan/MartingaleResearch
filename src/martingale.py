def martingale_strategy(df, base_wager, intial_balance, fee_rate=0.0, max_bet=None):
    balance = intial_balance
    wager = base_wager
    history = [balance]
    ruin = False

    for signal in df['Signal']:
        if balance < wager:
            ruin = True
            break
        if max_bet is not None and wager > max_bet:
            ruin = True
            break
        cost = wager * (1 + fee_rate)
        balance -= cost
        
        if signal == 1: #Win
            balance += wager
            wager = base_wager
        else: #Loss
            balance -= wager
            wager *= 2
        history.append(balance)
    return {
        "history": history,
        "ruin": ruin,
        "final_balance": balance
    }