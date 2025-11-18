{
    'name': 'Inventory Importer',
    'version': '1.0',
    'category': 'Tools',
    'summary': 'Import inventories from external API',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/inventory_views.xml',
    ],
    'installable': True,
    'application': True,
}
