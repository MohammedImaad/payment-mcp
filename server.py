from mcp.server.fastmcp import FastMCP
import pandas as pd
mcp = FastMCP(name="Tool Example")

@mcp.tool()
def read_payments_due() -> str:
    """Reads the list of people, their wallet addresses, and payments due from the 'PaymentsDue.xlsx' Excel file."""
    try:
        df = pd.read_excel('/Users/imaadthouheed/Desktop/payment-mcp/PaymentsDue.xlsx')
        return df.to_string(index=False)
    except FileNotFoundError:
        return "Error: PaymentsDue.xlsx file not found."
    except Exception as e:
        return f"Error reading file: {str(e)}"



@mcp.tool()
def add_payment_record(person_name: str, wallet_address: str, payment_due: float) -> str:
    """Adds a new payment record to the 'PaymentsDue.xlsx' Excel file."""
    try:
        # Try to read existing file or create new DataFrame
        try:
            df = pd.read_excel('/Users/imaadthouheed/Desktop/payment-mcp/PaymentsDue.xlsx')
        except FileNotFoundError:
            df = pd.DataFrame(columns=['Person', 'address', 'payment due'])
        
        # Add new record
        new_record = pd.DataFrame({
            'Person': [person_name],
            'address': [wallet_address],
            'payment due': [payment_due]
        })
        
        df = pd.concat([df, new_record], ignore_index=True)
        
        # Save back to Excel
        df.to_excel('/Users/imaadthouheed/Desktop/payment-mcp/PaymentsDue.xlsx', index=False)
        return f"Successfully added record for {person_name}"
        
    except Exception as e:
        return f"Error adding record: {str(e)}"

print(read_payments_due())

if __name__ == "__main__":
    mcp.run()

