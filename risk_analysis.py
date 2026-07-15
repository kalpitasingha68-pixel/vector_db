def analyze_risk(question):

    q = question.lower()

    if "gold" in q:
        return {
            "Investment":"Gold",
            "Risk":"Medium",
            "Return":"Moderate",
            "Liquidity":"High",
            "Volatility":"Medium",
            "Suggestion":"Good for diversification."
        }

    elif "stock" in q:

        return{
            "Investment":"Stocks",
            "Risk":"High",
            "Return":"High",
            "Liquidity":"High",
            "Volatility":"High",
            "Suggestion":"Suitable for long-term investors."
        }

    elif "fd" in q:

        return{
            "Investment":"Fixed Deposit",
            "Risk":"Low",
            "Return":"Low",
            "Liquidity":"Low",
            "Volatility":"Very Low",
            "Suggestion":"Safe investment."
        }

    else:

        return{
            "Investment":"General",
            "Risk":"Medium",
            "Return":"Medium",
            "Liquidity":"Medium",
            "Volatility":"Medium",
            "Suggestion":"Diversify your portfolio."
        }