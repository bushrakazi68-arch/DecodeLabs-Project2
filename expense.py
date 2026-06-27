"""
DecodeLabs - Industrial Training Kit
Project 2: Enterprise Expense Tracker (Web Interface Edition)

This script starts a local development server for your Expense Tracker.
Run the script, then open http://localhost:8081 in any web browser.
"""

import http.server
import json
import string
import urllib.parse

# Phase 2: State Preservation & Core Logic
# We initialize the backend database state in memory using standard types
EXPENSE_DATABASE = []


def add_expense(title: str, amount: float, category: str) -> str:
    """Validates inputs and processes the data state change safely."""
    if not title.strip():
        return "Error: Title cannot be empty."
    if amount <= 0:
        return "Error: Amount must be greater than zero."
        
    expense_item = {
        "title": html_escape(title),
        "amount": round(amount, 2),
        "category": html_escape(category)
    }
    EXPENSE_DATABASE.append(expense_item)
    return "Success: Expense logged securely."


def calculate_totals() -> dict:
    """Computes operational state metrics."""
    total = sum(item["amount"] for item in EXPENSE_DATABASE)
    count = len(EXPENSE_DATABASE)
    return {"total": total, "count": count}


def html_escape(text: str) -> str:
    """Sanitizes strings to protect user environment from script injection."""
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


# HTML UI Template for Phase 3 Delivery
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>DecodeLabs - Expense Core</title>
    <style>
        body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #0f172a; color: #e2e8f0; padding: 40px; display: flex; justify-content: center; }}
        .card {{ background-color: #1e293b; padding: 30px; border-radius: 12px; box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.3); max-width: 600px; width: 100%; border: 1px solid #334155; }}
        h2 {{ color: #38bdf8; margin-top: 0; text-align: center; border-bottom: 2px solid #334155; padding-bottom: 10px; }}
        label {{ display: block; margin: 15px 0 5px; font-weight: 600; color: #94a3b8; }}
        input, select {{ width: 100%; padding: 10px; border-radius: 6px; border: 1px solid #475569; background-color: #0f172a; color: #fff; box-sizing: border-box; font-size: 16px; }}
        button {{ width: 100%; background-color: #0284c7; color: white; padding: 12px; border: none; border-radius: 6px; font-size: 16px; font-weight: bold; cursor: pointer; margin-top: 20px; transition: background 0.2s; }}
        button:hover {{ background-color: #0369a1; }}
        .summary-banner {{ display: flex; justify-content: space-between; background: #0f172a; padding: 15px; border-radius: 6px; margin: 20px 0; border: 1px solid #334155; }}
        .metric {{ font-size: 14px; color: #94a3b8; }}
        .metric strong {{ font-size: 18px; color: #38bdf8; display: block; }}
        table {{ width: 100%; border-collapse: collapse; margin-top: 20px; }}
        th, td {{ padding: 10px; text-align: left; border-bottom: 1px solid #334155; }}
        th {{ color: #94a3b8; font-weight: 600; }}
        .amount-col {{ text-align: right; color: #f43f5e; font-family: monospace; font-size: 16px; }}
        .status-msg {{ padding: 10px; border-radius: 4px; font-size: 14px; margin-top: 10px; text-align: center; }}
        .status-success {{ background-color: rgba(16, 185, 129, 0.1); color: #10b981; border: 1px solid #10b981; }}
        .status-error {{ background-color: rgba(244, 63, 94, 0.1); color: #f43f5e; border: 1px solid #f43f5e; }}
    </style>
</head>
<body>
    <div class="card">
        <h2>DecodeLabs Expense Tracker</h2>
        
        <form method="POST" action="/add">
            <label for="title">Expense Description:</label>
            <input type="text" id="title" name="title" required placeholder="e.g., Cloud Server Utilities">
            
            <label for="amount">Amount ($):</label>
            <input type="number" id="amount" name="amount" step="0.01" min="0.01" required placeholder="0.00">
            
            <label for="category">Classification Category:</label>
            <select id="category" name="category">
                <option value="Infrastructure">Infrastructure</option>
                <option value="Operations">Operations</option>
                <option value="Marketing">Marketing</option>
                <option value="Development">Development</option>
            </select>
            
            <button type="submit">Commit Transaction To Ledger</button>
        </form>

        {status_placeholder}

        <div class="summary-banner">
            <div class="metric">Total Tracked Capital: <strong>${total_capital:.2f}</strong></div>
            <div class="metric">Logged Transactions: <strong>{transaction_count}</strong></div>
        </div>

        <h3>Financial Ledger Record</h3>
        <table>
            <thead>
                <tr>
                    <th>Description</th>
                    <th>Category</th>
                    <th style="text-align: right;">Amount</th>
                </tr>
            </thead>
            <tbody>
                {table_rows}
            </tbody>
        </table>
    </div>
</body>
</html>
"""


class ExpenseWebHandler(http.server.BaseHTTPRequestHandler):
    """System Interface Phase: Maps web interactions to state preservation engines."""
    
    def do_GET(self):
        """Phase 3 Provisioning: Generates and delivers the ledger dashboard interface."""
        self.render_dashboard()

    def do_POST(self):
        """Phase 1 Capture: Parses incoming pipeline streams and triggers mutations."""
        if self.path == "/add":
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length).decode('utf-8')
            params = urllib.parse.parse_qs(post_data)
            
            status_message = ""
            status_class = "status-error"
            
            try:
                # Safe data parsing and schema normalization
                title = params.get('title', [''])[0]
                amount = float(params.get('amount', [0])[0])
                category = params.get('category', ['Operations'])[0]
                
                # Commit to ledger state
                result = add_expense(title, amount, category)
                
                if "Success" in result:
                    status_class = "status-success"
                status_message = f"<div class='status-msg {status_class}'>{result}</div>"
                    
            except (ValueError, TypeError):
                status_message = "<div class='status-msg status-error'>Flawed structural payload dropped.</div>"
                
            self.render_dashboard(status_message)

    def render_dashboard(self, status_html=""):
        """Compiles transactional data arrays smoothly into layout elements."""
        metrics = calculate_totals()
        
        # Build dynamic HTML rows in efficient linear O(N) processing time
        rows_list = []
        for item in EXPENSE_DATABASE:
            rows_list.append(
                f"<tr><td>{item['title']}</td><td>{item['category']}</td>"
                f"<td class='amount-col'>-${item['amount']:.2f}</td></tr>"
            )
        
        table_rows = "".join(rows_list) if rows_list else "<tr><td colspan='3' style='color:#64748b; text-align:center;'>Ledger is empty.</td></tr>"
        
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        
        response_body = HTML_TEMPLATE.format(
            status_placeholder=status_html,
            total_capital=metrics["total"],
            transaction_count=metrics["count"],
            table_rows=table_rows
        )
        self.wfile.write(response_body.encode('utf-8'))

    def log_message(self, format, *args):
        return  # Prevent terminal pollution


if __name__ == "__main__":
    # Using Port 8081 so it does not conflict with your Project 3 setup
    PORT = 8081
    server = http.server.HTTPServer(('localhost', PORT), ExpenseWebHandler)
    print("=" * 60)
    print(f" DECODELABS EXPENSE TRACKER LIVE AT: http://localhost:{PORT} ")
    print(" [CONTROL] Press Ctrl+C in this terminal window to stop the server ")
    print("=" * 60)
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n[SYSTEM] Server safely shut down.")
        server.server_close()