import customtkinter as ctk
from tkcalendar import DateEntry
from app.database import Base, engine
from app.crud import (add_shipment, get_shipment, update_shipment, get_item_number, delete_shipment_item,
                      add_shipment_details, delete_shipment_details, edit_shipment_details, get_shipment_details, get_all_shipment_details)
from app.calc import calculate_total_price, base_cost
from app.export import export, export_all


Base.metadata.create_all(bind=engine)


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class App(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.geometry("1000x700")
        self.title("Shipment Management")

        self.current_page = None

        self.show_main_page()

    # -------------------------------------
    # PAGE NAVIGATION
    # -------------------------------------

    def clear_page(self):
        if self.current_page:
            self.current_page.destroy()

    def show_main_page(self):
        self.clear_page()

        self.current_page = MainPage(self)
        self.current_page.pack(fill="both", expand=True)

    def show_create_page(self):
        self.clear_page()

        self.current_page = CreateShipmentPage(self)
        self.current_page.pack(fill="both", expand=True)

    def show_create_items_page(self, shipment_number, flag):
        self.clear_page()

        self.current_page = CreateitemsPage(self, shipment_number, flag)
        self.current_page.pack(fill="both", expand=True)

    def show_edit_items_page(self, shipment_number):
        self.clear_page()

        self.current_page = EditItemsPage(self, shipment_number)
        self.current_page.pack(fill="both", expand=True)

    def show_edit_shipment_details_page(self, shipment_number):
        self.clear_page()

        self.current_page = EditShipmentDetailsPage(self, shipment_number)
        self.current_page.pack(fill="both", expand=True)

    def show_delete_items_page(self, shipment_number):
        self.clear_page()

        self.current_page = DeleteItem(self, shipment_number)
        self.current_page.pack(fill="both", expand=True)

# =========================================
# MAIN PAGE
# =========================================

class MainPage(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master)

        # -----------------------------
        # HEADER
        # -----------------------------

        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=20, pady=20)

        title = ctk.CTkLabel(
            header,
            text="Shipments",
            font=("Arial", 28, "bold")
        )
        title.pack(side="left")

        create_btn = ctk.CTkButton(
            header,
            text="Create Shipment",
            command=master.show_create_page
        )
        create_btn.pack(side="right", padx=5)

        export_all_btn = ctk.CTkButton(
            header,
            text="export all shipment details",
            command=self.export_all_shipment_details
        )
        export_all_btn.pack(side="right", padx=5)
        # -----------------------------
        # CARDS CONTAINER
        # -----------------------------

        self.cards_container = ctk.CTkScrollableFrame(self)
        self.cards_container.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        self.load_shipments()

    def export_all_shipment_details(self):
        try:
            export_all()
            label = ctk.CTkLabel(
                self,
                text=f" export successfull",
                text_color="green",
            )
            label.pack(pady=10)
        except Exception as e:
            label = ctk.CTkLabel(
                self,
                text=f"An error occurred during export: {str(e)}",
                text_color="red",
            )
            label.pack(pady=10)

    # ---------------------------------
    # LOAD SHIPMENTS
    # ---------------------------------

    def delete_shipment(self, shipment_number):
        confirm = ctk.CTkToplevel(self)
        confirm.title("Confirm Deletion")
        confirm.geometry("300x150")

        message = ctk.CTkLabel(
            confirm,
            text=f"Are you sure you want to delete shipment {shipment_number}?"
        )
        message.pack(pady=20)

        button_frame = ctk.CTkFrame(confirm)
        button_frame.pack()

        yes_btn = ctk.CTkButton(
            button_frame,
            text="Yes",
            command=lambda: [delete_shipment_details(shipment_number), confirm.destroy(), self.master.show_main_page()]
        )
        yes_btn.pack(side="left", padx=10)

        no_btn = ctk.CTkButton(
            button_frame,
            text="No",
            command=lambda: confirm.destroy()
        )
        no_btn.pack(side="left", padx=10)

    def shipment_details_window(self, shipment_number):
        details_window = ctk.CTkToplevel(self)
        shipment = get_shipment_details(shipment_number)
        details_window.title(f"Shipment {shipment} Details")
        details_window.geometry("400x400")

        details_label = ctk.CTkLabel(
            details_window,
            text=f"Shipment Number: {shipment.shipment_number}\n"
                 f"Acquisition Date: {shipment.acquisition_date}\n"
                 f"Release Date: {shipment.release_date}\n"
                 f"Arrival Date: {shipment.arrived_at_destination}\n"
                 f"Courier Name: {shipment.courier_name}\n"
                 f"Shipment Cost Excl. Fees: {shipment.shipment_cost_exc_fees}\n"
                 f"Shipping Fees: {shipment.shipment_fees}\n"
                 f"Bank Fees: {shipment.bank_fees}\n"
                 f"Customs Duty: {shipment.customs_duty}\n"
                 f"Other Fees: {shipment.other_fees}\n"
                 f"Total Cost: {shipment.total}"
        )
        details_label.pack(padx=20, pady=20)

    def load_shipments(self):

        shipments = get_all_shipment_details()

        for shipment in shipments:

            card = ctk.CTkFrame(
                self.cards_container,
                corner_radius=15
            )

            card.pack(
                fill="x",
                padx=10,
                pady=10
            )

            top = ctk.CTkFrame(card, fg_color="transparent")
            top.pack(fill="x", padx=15, pady=10)

            shipment_number = ctk.CTkLabel(
                top,
                text=f"Shipment number: {shipment.shipment_number}",
                font=("Arial", 18, "bold")
            )
            shipment_number.pack(anchor="w")

            customer = ctk.CTkLabel(
                card,
                text=f"Arrival Date: {shipment.arrived_at_destination.date()} | Courier: {shipment.courier_name}"
            )
            customer.pack(anchor="w", padx=15)

            destination = ctk.CTkLabel(
                card,
                text=f"price: {shipment.total}"
            )
            destination.pack(anchor="w", padx=15)

            bottom = ctk.CTkFrame(card, fg_color="transparent")
            bottom.pack(fill="x", padx=15, pady=10)

            buttons_frame = ctk.CTkFrame(bottom, fg_color="transparent")
            buttons_frame.pack(fill="x", side="right")

            show_details_btn = ctk.CTkButton(
                buttons_frame,
                text="details",
                width=80,
                command=lambda s_id=shipment.shipment_number: self.shipment_details_window(s_id)
            )
            show_details_btn.pack(side="right", padx=10)

            delete_btn = ctk.CTkButton(
                buttons_frame,
                text="Delete",
                width=80,
                command=lambda s_id=shipment.shipment_number: self.delete_shipment(s_id)
            )
            delete_btn.pack(side="right", padx=10)

            view_items_btn = ctk.CTkButton(
                buttons_frame,
                text="view items",
                width=80,
                command=lambda s_id=shipment.shipment_number: self.view_shipment_items(s_id)
            )
            view_items_btn.pack(side="right", padx=10)

            edit_shipment_items_btn = ctk.CTkButton(
                buttons_frame,
                text="Edit shipment items",
                command=lambda s_id=shipment.shipment_number: self.master.show_edit_items_page(s_id)
                )
            edit_shipment_items_btn.pack(side="right", padx=5)

            add_new_item_btn = ctk.CTkButton(
                buttons_frame,
                text="add new item",
                command = lambda s_id=shipment.shipment_number: self.master.show_create_items_page(s_id, flag="add")
            )
            add_new_item_btn.pack(side="right", padx=5)

            edit_shipment_btn = ctk.CTkButton(
                buttons_frame,
                text="Edit shipment",
                command=lambda s_id=shipment.shipment_number: self.master.show_edit_shipment_details_page(s_id)
            )
            edit_shipment_btn.pack(side="right", padx=5)

            delete_item = ctk.CTkButton(
                buttons_frame,
                text="delete items",
                command=lambda s_id=shipment.shipment_number: self.master.show_delete_items_page(s_id)
            )
            delete_item.pack(side="right", padx=5)

            export_frame = ctk.CTkFrame(card, fg_color="transparent")
            export_frame.pack(fill="x", padx=15, pady=10)

            export_btn = ctk.CTkButton(
                export_frame,
                text=f"export shipment {shipment.shipment_number} tables",
                command=lambda s_id=shipment.shipment_number: self.export_shipment_tabels(s_id)
            )
            export_btn.pack(side="right", padx=5)

    def export_shipment_tabels(self, shipment_number):
        if get_shipment_details(shipment_number):
            try:
                export(shipment_number)
                label = ctk.CTkLabel(
                    self,
                    text="exported successfully",
                    text_color="green",
                )
                label.pack(pady=10)
            except Exception as e:
                label = ctk.CTkLabel(
                    self,
                    text=f"An error occurred during export: {str(e)}",
                    text_color="red",
                )
                label.pack(pady=10)
        else:
            label = ctk.CTkLabel(
                self,
                text="Shipment number does not exist",
                text_color="red",
            )
            label.pack(pady=10)
        


    def view_shipment_items(self,shipment_number):
        items_window = ctk.CTkToplevel()
        frame = ctk.CTkScrollableFrame(items_window)
        frame.pack(fill="both", expand=True, padx=20, pady=20)
        items_window.title(f"Shipment {shipment_number} Items")
        items_window.geometry("500x500")

        items = get_shipment(shipment_number)
        if items:
            for item in items:
                item_num = ctk.CTkLabel(
                    frame,
                    text=f"Item {items.index(item) + 1}",
                    font=("Arial", 16, "bold")
                )
                item_num.pack(padx=20, pady=10)
                item_label = ctk.CTkLabel(
                    frame,
                    text=f"Item Ref: {item.item_ref_number} \n Description: {item.description} \n Qty: {item.qty} \n "
                        f"Price per item: {item.price_per_item} \n Total price: {item.total_price} \n "
                        f"Country of origin: {item.country_of_origin} \n"
                )
                item_label.pack(padx=20, pady=10)

# =========================================
# CREATE SHIPMENT PAGE
# =========================================

class CreateShipmentPage(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master)

        title = ctk.CTkLabel(
            self,
            text="Create Shipment",
            font=("Arial", 28, "bold")
        )

        title.pack(pady=30)

        frame = ctk.CTkScrollableFrame(self)
        frame.pack(fill="both", expand=True, padx=20, pady=20)

        self.shipment_number_entry = ctk.CTkEntry(
            frame,
            placeholder_text="shipment number",
            width=400
        )
        self.shipment_number_entry.pack(pady=10)

        self.aq_date_label = ctk.CTkLabel(
            frame,
            text="Acquisition date"
        )
        self.aq_date_label.pack(pady=5)
        self.aquisition_date_entry = DateEntry(
            frame,
            width=20,
            background="darkblue",
            foreground="white",
            borderwidth=2
        )
        self.aquisition_date_entry.pack(pady=10)

        self.rel_date_label = ctk.CTkLabel(
            frame,
            text="Release date"
        )
        self.rel_date_label.pack(pady=5)
        self.release_date_entry = DateEntry(
            frame,
            width=20,
            background="darkblue",
            foreground="white",
            borderwidth=2
        )
        self.release_date_entry.pack(pady=10)

        self.arr_date_label = ctk.CTkLabel(
            frame,
            text="Arrival date"
        )
        self.arr_date_label.pack(pady=5)
        self.arrival_date_entry = DateEntry(
            frame,
            width=20,
            background="darkblue",
            foreground="white",
            borderwidth=2
        )
        self.arrival_date_entry.pack(pady=10)

        self.courier_name_entry = ctk.CTkEntry(
            frame,
            placeholder_text="Courier Name",
            width=400
        )
        self.courier_name_entry.pack(pady=10)

        title = ctk.CTkLabel(
            frame,
            text="Cost Details",
            font=("Arial", 20, "bold")
        )
        title.pack(pady=30)

        self.shipment_cost_exc_fees_entry = ctk.CTkEntry(
            frame,
            placeholder_text="Shipment Cost Excluding Fees",
            width=400
        )
        self.shipment_cost_exc_fees_entry.pack(pady=10)

        self.shipping_fees_entry = ctk.CTkEntry(
            frame,
            placeholder_text="Shipping Fees",
            width=400
        )
        self.shipping_fees_entry.pack(pady=10)

        self.bank_fees_entry = ctk.CTkEntry(
            frame,
            placeholder_text="Bank Fees",
            width=400
        )
        self.bank_fees_entry.pack(pady=10)

        self.customs_fees_entry = ctk.CTkEntry(
            frame,
            placeholder_text="Customs and clearance fees",
            width=400
        )
        self.customs_fees_entry.pack(pady=10)

        self.other_fees_entry = ctk.CTkEntry(
            frame,
            placeholder_text="Other Fees",
            width=400
        )
        self.other_fees_entry.pack(pady=10)

        save_btn = ctk.CTkButton(
            self,
            text="Save Shipment",
            width=200,
            command=self.save_shipment
        )

        save_btn.pack(pady=30)

        cancel_btn = ctk.CTkButton(
            self,
            text="Cancel",
            width=200,
            command=self.master.show_main_page
        )
        cancel_btn.pack(pady=10)

    # ---------------------------------
    # SAVE SHIPMENT
    # ---------------------------------

    def save_shipment(self):

        shipment = get_shipment_details(self.shipment_number_entry.get())
        if shipment:
            label = ctk.CTkLabel(
                self,
                text="Shipment number already exists. Please choose a different number.",
                text_color="red"
            )
            label.pack(pady=10)
            return

        shipment_number = int(self.shipment_number_entry.get())
        acquisition_date = self.aquisition_date_entry.get_date()
        release_date = self.release_date_entry.get_date()
        arrival_date = self.arrival_date_entry.get_date()
        courier_name = self.courier_name_entry.get()
        bank_fees = float(self.bank_fees_entry.get())
        customs_fees = float(self.customs_fees_entry.get())
        other_fees = float(self.other_fees_entry.get())
        shipment_cost_exc_fees = float(self.shipment_cost_exc_fees_entry.get())
        shipping_fees = float(self.shipping_fees_entry.get())
        add_shipment_details(shipment_number, acquisition_date, release_date, arrival_date, courier_name, shipment_cost_exc_fees,
                            shipping_fees, bank_fees, customs_fees, other_fees,
                            base_cost(float(shipment_cost_exc_fees), float(shipping_fees), float(bank_fees), float(customs_fees), float(other_fees)))
        # Redirect back to main page
        self.master.show_create_items_page(shipment_number, flag="create")

# =========================================
# CREATE ITEMS PAGE
# =========================================

class CreateitemsPage(ctk.CTkFrame):

    def add_item_row(self):

        item_index = ctk.CTkLabel(
            self.items_container,
            text=f"Item {len(self.item_rows) + 1}",
            font=("Arial", 16, "bold")
        )
        item_index.pack(pady=5)

        item_ref_num = ctk.CTkEntry(
            self.items_container,
            placeholder_text="Item reference number",
            width=400
        )
        item_ref_num.pack(pady=5)

        description = ctk.CTkEntry(
            self.items_container,
            placeholder_text="Description",
            width=400
        )
        description.pack(pady=5)

        qty = ctk.CTkEntry(
            self.items_container,
            placeholder_text="Quantity",
            width=400
        )
        qty.pack(pady=5)

        price_per_item = ctk.CTkEntry(
            self.items_container,
            placeholder_text="Price per item",
            width=400
        )
        price_per_item.pack(pady=5)

        country_of_origin = ctk.CTkEntry(
            self.items_container,
            placeholder_text="Country of origin",
            width=400
        )
        country_of_origin.pack(pady=5)

        self.item_rows.append({
            "item_index": item_index,
            "item_ref_num": item_ref_num,
            "description": description,
            "qty": qty,
            "price_per_item": price_per_item,
            "country_of_origin": country_of_origin
        })

    def __init__(self, master, shipment_number, flag):
        super().__init__(master)
        self.shipment_number = shipment_number
        self.item_rows = []
        self.flag = flag

        title = ctk.CTkLabel(
            self,
            text="Add Shipment items",
            font=("Arial", 28, "bold")
        )
        title.pack(pady=30)

        back_btn = ctk.CTkButton(
            self,
            text="back",
            width=80,
            command=self.master.show_create_page
        )
        back_btn.pack(side="top", pady=10)

        frame = ctk.CTkScrollableFrame(self)
        frame.pack(fill="both", expand=True, padx=20, pady=20)

        self.items_container = ctk.CTkFrame(
            frame,
            height=300,
            width=frame.winfo_width() - 40
        )
        
        self.items_container.pack(pady=20)

        self.add_item_row()

        add_item_btn = ctk.CTkButton(
            self,
            text="+ Add Item",
            command=self.add_item_row
        )
        add_item_btn.pack(pady=10)

        remove_item_btn = ctk.CTkButton(
            self,
            text="- remove Item",
            command=self.remove_item_row
        )
        remove_item_btn.pack(pady=10)

        save_btn = ctk.CTkButton(
            self,
            text="Save items",
            width=200,
            command=self.save_items
        )

        save_btn.pack(pady=30)
        cancel_btn = ctk.CTkButton(
            self,
            text="Cancel",
            width=200,
            command=self.cancel_shipment
        )
        cancel_btn.pack(pady=10)

    # ---------------------------------
    # SAVE ITEMS
    # ---------------------------------

    def save_items(self):
        shipment_number = self.shipment_number
        if self.item_rows != [] and shipment_number:
            for item in self.item_rows:
                item_ref_num = item["item_ref_num"].get()
                description = item["description"].get()
                qty = item["qty"].get()
                price_per_item = item["price_per_item"].get()
                country_of_origin = item["country_of_origin"].get()

                if get_item_number(item_ref_num, shipment_number):
                    message_window = ctk.CTkToplevel()
                    message_window.title("Warning")
                    message_window.geometry("400x100")
                    label = ctk.CTkLabel(
                        message_window,
                        text=f"item {item_ref_num} was not added, it already exists in shipment {shipment_number}",
                        text_color="red",
                    )
                    label.pack(pady=10)
                    self.master.show_main_page()
                    return

                total_price = calculate_total_price(float(qty), float(price_per_item))

                add_shipment(int(shipment_number), int(item_ref_num), description, int(qty), float(price_per_item), total_price, country_of_origin)
            self.master.show_main_page()
        else:
            label = ctk.CTkLabel(
                self,
                text="Please fill in the shipment number and at least one item to save",
                text_color="red"
            )
            label.pack(pady=10)

    # ---------------------------------
    # DELETE ITEMS AND CANCLE SHIPMENT
    # ---------------------------------
    def cancel_shipment(self):
        shipment_number = self.shipment_number
        if shipment_number and self.flag == "create":
            delete_shipment_details(shipment_number)
            self.master.show_main_page()
        if shipment_number and self.flag == "add":
            self.master.show_main_page()

    
    def remove_item_row(self):
        if len(self.item_rows) > 1:
            item = self.item_rows.pop()
            for widget in [item["item_index"], item["item_ref_num"], item["description"], item["qty"], item["price_per_item"], item["country_of_origin"]]:
                widget.destroy()

        else:
            label = ctk.CTkLabel(
                self,
                text="At least one item is required",
                text_color="red"
            )
            label.pack(pady=10)
            

# =========================================
# EDIT ITEMS PAGE
# =========================================

class EditItemsPage(ctk.CTkFrame):

    def __init__(self,master, shipment_number):
        super().__init__(master)
        self.shipment_number=shipment_number
        title = ctk.CTkLabel(
            self,
            text="Edit Shipment items",
            font=("Arial", 28, "bold")
        )
        title.pack(pady=30)

        self.item_ref_num = ctk.CTkEntry(
            self,
            placeholder_text="Item reference number",
            width=400
        )
        self.item_ref_num.pack(pady=5)

        self.description = ctk.CTkEntry(
            self,
            placeholder_text="Description",
            width=400
        )
        self.description.pack(pady=5)

        self.qty = ctk.CTkEntry(
            self,
            placeholder_text="Quantity",
            width=400
        )
        self.qty.pack(pady=5)

        self.price_per_item = ctk.CTkEntry(
            self,
            placeholder_text="Price per item",
            width=400
        )
        self.price_per_item.pack(pady=5)

        self.country_of_origin = ctk.CTkEntry(
            self,
            placeholder_text="Country of origin",
            width=400
        )
        self.country_of_origin.pack(pady=5)

        save_btn = ctk.CTkButton(
            self,
            text="save changes",
            width=200,
            command=self.save_item_edit
        )
        save_btn.pack(pady=30)

        done_btn = ctk.CTkButton(
            self,
            text="Done",
            width=80,
            command=self.master.show_main_page
        )
        done_btn.pack(pady=10)

        back_btn = ctk.CTkButton(
            self,
            text="back",
            width=80,
            command=self.master.show_main_page
        )
        back_btn.pack(pady=10)

    def save_item_edit(self):
        if not self.item_ref_num.get() and not self.shipment_number:
            label = ctk.CTkLabel(
                self,
                text="Please enter the item reference and shipment numbers to edit",
                text_color="red"
            )
            label.pack(pady=10)
            return
        item = get_item_number(self.item_ref_num.get(), self.shipment_number)
        if not item:
            label = ctk.CTkLabel(
                self,
                text="Item reference number or shipment number does not exist. Please enter valid numbers.",
                text_color="red"
            )
            label.pack(pady=10)
            return
        item_ref_num = self.item_ref_num.get()
        shipment_number = self.shipment_number
        description = self.description.get()
        qty = self.qty.get()
        price_per_item = self.price_per_item.get()
        country_of_origin = self.country_of_origin.get()
        if qty == "":
            qty = None
        if price_per_item == "":
            price_per_item = None
        if country_of_origin == "":
            country_of_origin = None
        if description == "":
            description = None
        if qty is None and price_per_item is None:
            total_price = None
        elif qty is None:
            total_price = calculate_total_price(float(item.qty), float(price_per_item))
        elif price_per_item is None:
            total_price = calculate_total_price(float(qty), item.price_per_item)
        else:
            total_price = calculate_total_price(float(qty), float(price_per_item))
        update_shipment(item_ref_num, shipment_number, description=description, qty=qty, price_per_item=price_per_item,total_price=total_price, country_of_origin=country_of_origin)

# ---------------------------------
# EDIT SHIPMENT
# ---------------------------------
class EditShipmentDetailsPage(ctk.CTkFrame):

    def __init__(self, master, shipment_number):
        super().__init__(master)
        self.shipment_number = shipment_number

        title = ctk.CTkLabel(
            self,
            text="Edit Shipment Details",
            font=("Arial", 28, "bold")
        )
        title.pack(pady=30)

        self.aq_date_label = ctk.CTkLabel(
            self,
            text="Acquisition date"
        )
        self.aq_date_label.pack(pady=5)
        self.aquisition_date_entry = DateEntry(
            self,
            width=20,
            background="darkblue",
            foreground="white",
            borderwidth=2
        )
        self.aquisition_date_entry.pack(pady=10)

        self.rel_date_label = ctk.CTkLabel(
            self,
            text="Release date"
        )
        self.rel_date_label.pack(pady=5)
        self.release_date_entry = DateEntry(
            self,
            width=20,
            background="darkblue",
            foreground="white",
            borderwidth=2
        )
        self.release_date_entry.pack(pady=10)

        self.arr_date_label = ctk.CTkLabel(
            self,
            text="Arrival date"
        )
        self.arr_date_label.pack(pady=5)
        self.arrival_date_entry = DateEntry(
            self,
            width=20,
            background="darkblue",
            foreground="white",
            borderwidth=2
        )
        self.arrival_date_entry.pack(pady=10)

        self.courier_name_entry = ctk.CTkEntry(
            self,
            placeholder_text="Courier Name",
            width=400
        )
        self.courier_name_entry.pack(pady=10)

        title = ctk.CTkLabel(
            self,
            text="Cost Details",
            font=("Arial", 20, "bold")
        )
        title.pack(pady=30)

        self.shipment_cost_exc_fees_entry = ctk.CTkEntry(
            self,
            placeholder_text="Shipment Cost Excluding Fees",
            width=400
        )
        self.shipment_cost_exc_fees_entry.pack(pady=10)

        self.shipping_fees_entry = ctk.CTkEntry(
            self,
            placeholder_text="Shipping Fees",
            width=400
        )
        self.shipping_fees_entry.pack(pady=10)

        self.bank_fees_entry = ctk.CTkEntry(
            self,
            placeholder_text="Bank Fees",
            width=400
        )
        self.bank_fees_entry.pack(pady=10)

        self.customs_fees_entry = ctk.CTkEntry(
            self,
            placeholder_text="Customs and clearance fees",
            width=400
        )
        self.customs_fees_entry.pack(pady=10)

        self.other_fees_entry = ctk.CTkEntry(
            self,
            placeholder_text="Other Fees",
            width=400
        )
        self.other_fees_entry.pack(pady=10)

        save_btn = ctk.CTkButton(
            self,
            text="Save Shipment",
            width=200,
            command=self.save_edit_shipment
        )

        save_btn.pack(pady=30)

        cancel_btn = ctk.CTkButton(
            self,
            text="Cancel",
            width=200,
            command=self.master.show_main_page
        )
        cancel_btn.pack(pady=10)

    def save_edit_shipment(self):

        if not self.shipment_number:
            label = ctk.CTkLabel(
                self,
                text="Please enter a shipment number to edit",
                text_color="red",
            )
            label.pack(pady=10)
            return
        if not get_shipment_details(self.shipment_number):
            label = ctk.CTkLabel(
                self,
                text="Shipment number does not exist",
                text_color="red",
            )
            label.pack(pady=10)
            return
        if not self.aquisition_date_entry.get_date() or not self.release_date_entry.get_date() or not self.arrival_date_entry.get_date() or self.courier_name_entry.get() == "" or self.bank_fees_entry.get() == "" or self.customs_fees_entry.get() == "" or self.other_fees_entry.get() == "" or self.shipment_cost_exc_fees_entry.get() == "" or self.shipping_fees_entry.get() == "":
            label = ctk.CTkLabel(
                self,
                text="Please fill all fields to edit",
                text_color="red",
            )
            label.pack(pady=10)
            return
        shipment_number = self.shipment_number
        acquisition_date = self.aquisition_date_entry.get_date()
        release_date = self.release_date_entry.get_date()
        arrival_date = self.arrival_date_entry.get_date()
        courier_name = self.courier_name_entry.get()
        bank_fees = float(self.bank_fees_entry.get())
        customs_fees = float(self.customs_fees_entry.get())
        other_fees = float(self.other_fees_entry.get())
        shipment_cost_exc_fees = float(self.shipment_cost_exc_fees_entry.get())
        shipping_fees = float(self.shipping_fees_entry.get())


        edit_shipment_details(shipment_number, acquisition_date, release_date, arrival_date, courier_name, shipment_cost_exc_fees,
                            shipping_fees, bank_fees, customs_fees, other_fees,
                            base_cost(float(shipment_cost_exc_fees), float(shipping_fees), float(bank_fees), float(customs_fees), float(other_fees)))
        self.master.show_main_page()
        
# ---------------------------------
# DELETE ITEMS AND CANCLE SHIPMENT
# ---------------------------------

class  DeleteItem(ctk.CTkFrame):
    
    def __init__(self, master, shipment_number):
        super().__init__(master)
        self.shipment_number = shipment_number

        title = ctk.CTkLabel(
            self,
            text="Delete Shipment Item",
            font=("Arial", 28, "bold")
        )
        title.pack(pady=30)

        self.item_ref_num = ctk.CTkEntry(
            self,
            placeholder_text="Item reference number",
            width=400
        )
        self.item_ref_num.pack(pady=5)

        delete_btn = ctk.CTkButton(
            self,
            text="Delete Item",
            width=200,
            command=self.delete_item
        )
        delete_btn.pack(pady=30)

        cancel_btn = ctk.CTkButton(
            self,
            text="Cancel",
            width=200,
            command=self.master.show_main_page
        )
        cancel_btn.pack(pady=10)

    def delete_item(self):
        if not self.item_ref_num.get() and not self.shipment_number:
            label = ctk.CTkLabel(
                self,
                text="Please enter the item reference and shipment numbers to delete",
                text_color="red"
            )
            label.pack(pady=10)
            return
        item = get_item_number(self.item_ref_num.get(), self.shipment_number)
        if not item:
            label = ctk.CTkLabel(
                self,
                text="Item reference number or shipment number does not exist. Please enter valid numbers.",
                text_color="red"
            )
            label.pack(pady=10)
            return
        delete_shipment_item(self.item_ref_num.get(), self.shipment_number)
        label = ctk.CTkLabel(
                self,
                text="Item deleted successfully",
                text_color="green"
            )
        label.pack(pady=10)
        
# =========================================
# RUN APP
# =========================================

app = App()
app.mainloop()