"""Our first, wrong order, only for the measurement: the AI thinks before the customer gets the reply."""
import runpy, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R))
import leads
def receive(con, name, tel, email, message, source="website", path=None, **how):
    n, new = leads.save(con, name, tel, email, message, source)
    if not new: return n, "already here", 0
    leads.set_heat(con, n, *(lambda a: (a[0], "ai", a[1]))(leads.think(message)))
    return n, leads.answer(con, n, **how), 0
if not hasattr(leads, "right_order"): leads.right_order = leads.receive
leads.receive = receive
try: runpy.run_path(str(R / "form.py"), run_name="__main__")
finally: leads.receive = leads.right_order
