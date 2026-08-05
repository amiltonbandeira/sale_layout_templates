# -*- coding: utf-8 -*-
{
    'name': 'Layout Templates',
    'version': '18.0.1.0.1',
    'category': 'Sales/Sales',
    'summary': 'Sale Layout Templates',
    'author': 'Amilton Bandeira',
    'depends': [
        'base',
        'sale_management',
    ],
    'data': [
        'report/sale_layout_actions.xml',
        'report/sale_layout_ft_nc_ao2_templates.xml',
        'report/sale_layout_ft_nc_int_templates.xml',
        'report/sale_layout_ft_nc_ao2_invoice_templates.xml',
        'report/sale_layout_ft_nc_in_invoice_templates.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}