{
    'name': 'App Access',
    'version': '1.0',
    'category': 'Administration',
    'summary': 'Manage application access rights',
    'description': """
This module provides a framework for managing application access rights and controlling visibility of menus/apps.
    """,
    'depends': ['base'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
