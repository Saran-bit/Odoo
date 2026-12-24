# -*- coding: utf-8 -*-
#############################################################################
#
#    JK Digital Mart
#
#    Copyright (C) 2026-TODAY JK Digital Mart(<https://www.jkdigitalmart.com>)
#    Author: JK Digital Mart(<https://www.jkdigitalmart.com>)
#
#    You can modify it under the terms of the GNU AFFERO
#    GENERAL PUBLIC LICENSE (AGPL v3), Version 3.
#
#    This program is distributed in the hope that it will be useful,
#    but WITHOUT ANY WARRANTY; without even the implied warranty of
#    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#    GNU AFFERO GENERAL PUBLIC LICENSE (AGPL v3) for more details.
#
#    You should have received a copy of the GNU AFFERO GENERAL PUBLIC LICENSE
#    (AGPL v3) along with this program.
#    If not, see <http://www.gnu.org/licenses/>.
#
#############################################################################
{
    'name': 'CRM Opportunity Yearly Sequencer',
    'version': '19.0.1.0.0',
    'category': 'Sales/CRM',
    'summary': 'Automatic yearly sequence generation for CRM opportunities',
    'description': """This module adds automatic yearly sequence numbers to CRM opportunities.
     It provides a dedicated sequence, assigns the code when opportunities are created,
     and backfills missing codes on module installation.""",
    'author': 'JK Digital Mart',
    'company': 'JK Digital Mart',
    'maintainer': 'JK Digital Mart',
    'website': 'https://www.jkdigitalmart.com',
    'depends': ['crm'],
    'data': [
        'data/jk_crm_opportunity_yearly_sequencer_data.xml',
        'views/crm_lead_views.xml'
    ],
    'images': ['static/description/banner.jpg'],
    'license': 'AGPL-3',
    'post_init_hook': 'assign_missing_opportunity_codes_post_init',
    'installable': True,
    'auto_install': False,
    'application': False,
}
