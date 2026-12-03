# Hotel

An Odoo 15 module for registering hotel guests and the apartments they stay in.

This is my second practice module, built during my co-op training (CAS400) at iLines while following the Odoo 15 Development Tutorials (videos 1 to 14).

## Features

- Register every guest with a name, reference, age, phone and gender
- Store the apartment details: floor, apartment number (max 3 digits) and apartment degree
- Reception notes for each guest
- List view with reference, name, gender, apartment number and floor
- Form view organised into sections (Guest Info, Apartment Info, Reception Notes)
- Search by guest name or reference
- Filters by gender, apartment degree (Normal, Five Stars, VIP) and older guests
- Group By apartment degree
- Sample data with 29 guests

## Module Structure

```
hotel_module/
├── __init__.py
├── __manifest__.py
├── data/
│   └── guests_data.xml          # 29 sample guests
├── models/
│   ├── __init__.py
│   └── guests.py                # hotel.guests model
├── security/
│   └── ir.model.access.csv      # access rights for internal users
├── static/description/
│   └── icon.png
└── views/
    ├── menu.xml                 # root and parent menus
    └── guests.xml               # tree, form, search views, action and menu
```

## Model: `hotel.guests`

| Field | Type | Description |
|---|---|---|
| `name` | Char | Guest first name (required) |
| `ref` | Char | Guest reference, e.g. HG-001 (required) |
| `gender` | Selection | Male / Female |
| `phone` | Char | Phone number |
| `age` | Integer | Guest age |
| `apartment_floor` | Selection | Ground / First / Second / Third Floor (required) |
| `apartment_number` | Char | Apartment number, max 3 characters (required) |
| `apartment_degree` | Selection | Normal / Five Stars / VIP (required) |
| `notes` | Text | Reception notes |

## Requirements

- Odoo 15.0 (Community)
- Python 3.10
- PostgreSQL

## Installation

1. Copy the `hotel_module` folder into your custom addons directory.
2. Add the directory to `addons_path` in `odoo.conf`.
3. Restart the Odoo server.
4. Activate Developer Mode, open **Apps**, click **Update Apps List**.
5. Search for **HOTEL** and click **Install**.

## Author

Khalid Batis
