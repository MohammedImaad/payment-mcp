# 💸 Money Owed MCP

This is a simple [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) server built with **FastMCP** and **pandas**.  
It was designed to **compliment [Latinum.ai](https://latinum.ai/)**, which is already integrated into Claude Desktop.  

With this MCP, you can:
- View all payments you need to make from a local Excel file (`PaymentsDue.xlsx`).
- Add new payment records (person, wallet address, and amount owed).
- Use **Latinum** to directly process payments to private addresses from the Excel records.

---

## 🚀 Features

- **Read Payments Due**  
  Quickly see the list of people, wallet addresses, and pending payments.

- **Add Payment Record**  
  Add a new person, their wallet address, and amount owed to the Excel file.

- **Latinum Integration**  
  Since Latinum is already installed in Claude Desktop, you can use this MCP to fetch pending payments and then process them seamlessly with Latinum.

- **Learning MCPs**  
  This basic MCP was created to **learn how to build MCP servers** and explore how they can **compliment existing AI agents like Latinum**.

---

## 🤯 Why MCPs Are Fascinating

Normally, when we build integrations, we have to define endpoints, APIs, and handlers.  
With MCPs, it’s different: you just **tell the MCP what to do**, and it exposes tools automatically in your AI assistant.  
This makes it extremely powerful and simple for building useful extensions.

---

## ⚙️ Setup

### 1. Clone and Install
```bash
git clone https://github.com/yourusername/payment-mcp.git
cd payment-mcp
python3 -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Project Structure
```
payment-mcp/
│── server.py          # Main MCP server
│── PaymentsDue.xlsx   # Excel file storing payment records
│── venv/              # Virtual environment
│── images/            # Folder for screenshots
```

### 3. Run the MCP
```bash
python server.py
```

---

## 🖥️ Adding MCP to Claude Desktop

1. Open **Claude Desktop**.  
2. Go to **Settings → Developer → Edit Config**.  
3. Add the following entry to your config file:

```json
"money-owed-server": {
  "command": "/Path/to/payment-mcp/venv/bin/python",
  "args": ["/Path/to/payment-mcp/server.py"]
}
```

4. Save and restart Claude Desktop.  
5. You’ll now see `money-owed-server` listed under available MCP tools. 🎉  

### Example Screenshots
- Adding MCP to Claude config:  
  ![Claude Config](images/claude-config.png)

- Viewing payments due in Claude:  
  ![Payments Due](images/payments-due.png)

- Adding a new record in Claude:  
  ![Add Record](images/add-record.png)

---

## 📊 Example Usage

- **Check payments due**  
  ```python
  read_payments_due()
  ```

- **Add a new record**  
  ```python
  add_payment_record("Alice", "WalletAddress123", 50.0)
  ```

---

## 🔮 Next Steps

- Automate making payments directly from the MCP via Latinum.  
- Add validation for wallet addresses.  
- Add optional notifications/reminders for due payments.  

---

## 📚 Credits

- Built with [FastMCP](https://pypi.org/project/fastmcp/)  
- Inspired by [Latinum.ai](https://latinum.ai/)  
- Created as a **learning project** to explore the potential of MCPs.
