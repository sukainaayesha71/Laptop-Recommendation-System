from pyswip import Prolog
import os

# Load Prolog file
prolog = Prolog()
kb_path = os.path.join(os.path.dirname(__file__), "knowledge_base.pl")
prolog.consult(kb_path)

def get_recommendations(purpose, budget):
    """Query Prolog for best matching laptops."""
    query = f"best_match(Laptop, {purpose}, {budget})"
    try:
        results = list(prolog.query(query))
        laptops = [r["Laptop"] for r in results]
        return laptops
    except Exception as e:
        print(f"Prolog query error: {e}")
        return []

def get_explanation(laptop_name):
    """Get details about a specific laptop."""
    query = f"laptop({laptop_name}, Brand, Price, RAM, Storage, GPU, Battery, Weight, CPU, Purpose)"
    try:
        results = list(prolog.query(query))
        if results:
            r = results[0]
            return (f"Brand: {r['Brand']} | Price: PKR {r['Price']:,} | "
                    f"RAM: {r['RAM']}GB | Storage: {r['Storage']}GB | "
                    f"GPU: {r['GPU']} | Battery: {r['Battery']}h | Best for: {r['Purpose']}")
        return "Details not available."
    except Exception as e:
        return f"Error: {e}"
# ✅ MAIN BLOCK (FIXED)
if __name__ == "__main__":
     print(get_recommendations("student", 120000))