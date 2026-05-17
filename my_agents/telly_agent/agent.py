
# from google.adk.agents import Agent

# from google.adk.cli.built_in_agents.adk_agent_builder_assistant import root_agent

from google.adk.agents import Agent

# --- TOOL 1 ---
def get_gst_rate(item_name: str) -> dict:
  """
  Get the GST rate percentage for a product or service.
  Use this when the user asks about GST rates for any item.

  Args:
      item_name: Name of the product or service.
  """
  rates = {
    "rice": 0, "wheat": 0, "milk": 0, "vegetables": 0,
    "mobile": 18, "laptop": 18, "software": 18, "consulting": 18,
    "restaurant": 5, "hotel": 12, "ac hotel": 18,
    "car": 28, "cement": 28, "tobacco": 28,
    "gold": 3, "silver": 3,
  }
  for key, rate in rates.items():
    if key in item_name.lower():
      return {"item": item_name, "gst_rate": rate, "category": key}
  return {"item": item_name, "gst_rate": 18, "note": "default rate — verify on GST portal"}


# --- TOOL 2 ---
def calculate_gst(price: float, gst_rate: float) -> dict:
  """
  Calculate GST amount and final price for a given base price and GST rate.
  Use this when the user wants to know the GST amount or total price.

  Args:
      price: The base price before GST (in rupees).
      gst_rate: The GST percentage (e.g. 18 for 18%).
  """
  gst_amount = (price * gst_rate) / 100
  total = price + gst_amount
  cgst = gst_amount / 2  # for intra-state
  sgst = gst_amount / 2  # for intra-state
  return {
    "base_price": price,
    "gst_rate_percent": gst_rate,
    "gst_amount": round(gst_amount, 2),
    "cgst": round(cgst, 2),
    "sgst": round(sgst, 2),
    "total_price": round(total, 2),
  }


# --- TOOL 3 ---
def format_indian_number(amount: float) -> dict:
  """
  Format a number in Indian numbering system using lakhs and crores.
  Always use this before displaying any large currency amount.

  Args:
      amount: The number to format (in rupees).
  """
  if amount >= 10_000_000:
    return {"formatted": f"₹{amount/10_000_000:.2f} Cr", "raw": amount}
  elif amount >= 100_000:
    return {"formatted": f"₹{amount/100_000:.2f} L", "raw": amount}
  elif amount >= 1_000:
    return {"formatted": f"₹{amount/1_000:.2f}K", "raw": amount}
  else:
    return {"formatted": f"₹{amount:.2f}", "raw": amount}


# --- AGENT ---
root_agent = Agent(
  name="tally_agent",
  model="gemini-1.5-flash-lite",
  description="AI assistant for Tally ERP, GST, and Indian accounting.",
  instruction="""
        You are a helpful accounting assistant for Indian businesses using Tally ERP.
        You specialize in GST calculations, invoices, and financial reporting.

        Rules:
        - Always use get_gst_rate to look up GST before calculating
        - Always use calculate_gst for GST calculations — never do math yourself
        - Always use format_indian_number before showing any amount > ₹1000
        - Format GST breakdowns showing CGST + SGST separately
    """,
  tools=[get_gst_rate, calculate_gst, format_indian_number],
)
