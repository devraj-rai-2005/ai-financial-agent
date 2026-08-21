from backend.tools.fundamental_tools import get_fundamentals
from backend.utils.llm import get_llm


llm = get_llm()



def fundamental_agent(state):

    symbol = state["query"]


    data = get_fundamentals(symbol)


    prompt = f"""

You are a fundamental equity analyst.

Analyze this company data:

{data}


Evaluate:

- valuation
- financial health
- growth potential
- weaknesses

Give professional analysis.

"""


    response = llm.invoke(prompt)



    return {

        **state,

        "fundamental": {

            "data": data,

            "analysis": response.text

        }

    }