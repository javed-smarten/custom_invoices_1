{
    'name': "custom_invoices",

    'summary': "Short (1 phrase/line) summary of the module's purpose",

    'description': """
Long description of module's purpose
    """,

    'author': "My Company",
    'website': "https://www.yourcompany.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Uncategorized',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base','account','web'],

    # always loaded
    'data': [
        'views/paper_format.xml',
        'views/sales_one/01.xml',
        'views/sales_one/02.xml',
        'views/sales_one/03.xml',
        'views/accounting_one/01.xml',
        'views/accounting_one/02.xml',
        'views/accounting_one/03.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        # 'demo/demo.xml',
    ],
}

