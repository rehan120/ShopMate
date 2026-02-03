from fpdf import FPDF
class Item:
    """
    A simple class which is going to get item's from the User.
    """
    def __init__(self, name, quantity, price):
        self.item_name = name
        self.item_quantity = quantity
        self.item_price = price
        self.total_price = quantity * price

class Receipt:
    def __init__(self):
        self.pdf = FPDF(orientation='P', unit="mm", format="A4")
        self.pdf.add_page()

    def add_customer(self, name, phone):
        self.customer_name = name
        self.customer_phone = phone

        #     Also putting header of PDF document
        self.pdf.ln(10)
        self.pdf.set_font("Arial", "B", 18)
        self.pdf.set_fill_color(200, 220, 255)
        self.pdf.cell(80, 10, "Item", border=1, align="C", fill=True)
        self.pdf.cell(30, 10, "Qty", border=1, align="C", fill=True)
        self.pdf.cell(40, 10, "Unit Price", border=1, align="C", fill=True)
        self.pdf.cell(40, 10, "Total", border=1, align="C", fill=True)

    def add_item(self, name, price, quantity):
        item = Item(name,price,quantity)
        total_price = price * quantity

        #  Adding item to the row
        self.pdf.ln()
        self.pdf.set_font("Arial", size=14)
        self.pdf.cell(80, 10, item.item_name, border=1)
        self.pdf.cell(30, 10, str(item.item_quantity), border=1, align="C")
        self.pdf.cell(40, 10, str(item.item_price), border=1, align="C")
        self.pdf.cell(40, 10, str(total_price), border=1, align="C")


    def generate(self):
        file_name = input("Enter file name:- ")
        self.pdf.output(f"{file_name}.pdf")
        print('Your PDF is generated Successfully..')


# Building user Prompt
print("_____________________________ Welcome to the Awan Tracer Receipt Manager________________________________________________ ")
print("Adding Cusotmer")
customer_name = input("Enter cusotmer name:- ")
customer_phone = input("Enter cusomter Phone:- ")
receipt = Receipt()
receipt.add_customer(customer_name,customer_phone)

while True:
    user_prompt = input("Add, generate, exit:- ")
    match user_prompt:
        case "Add":
            item_name = input("Enter item_name:- ")
            item_quantity = int(input(f"Enter {item_name} Quantity:- "))
            item_price = int(input(f"Enter {item_name} Price:- "))
            receipt.add_item(item_name,item_price, item_quantity)
            continue
        case "generate":
            receipt.generate()
            break
        case "exit":
            break

