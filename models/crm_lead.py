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
from odoo import api, fields, models

class CrmLead(models.Model):
    _inherit = 'crm.lead'

    opportunity_code = fields.Char(
        string="Sequence",
        help='CRM Opportunity Yearly Sequencer',
        readonly=True,
        copy=False,
        index=True,
    )

    @api.model_create_multi
    def create(self, vals_list):
        seq = self.env['ir.sequence'].sudo()
        for vals in vals_list:
            if vals.get('type') == 'opportunity' and not vals.get('opportunity_code'):
                vals['opportunity_code'] = seq.next_by_code('code.opportunity.crm')
        return super().create(vals_list)

    def write(self, vals):
        res = super().write(vals)
        if vals.get('type') == 'opportunity':
            seq = self.env['ir.sequence'].sudo()
            for lead in self.filtered(lambda r: r.type == 'opportunity' and not r.opportunity_code):
                lead.opportunity_code = seq.next_by_code('code.opportunity.crm')
        return res

    @api.model
    def _assign_missing_opportunity_codes(self):
        """Assign sequence codes to existing records missing a code."""
        seq = self.env["ir.sequence"].sudo()
        leads = (
            self.sudo()
            .with_context(active_test=False)
            .search([("opportunity_code", "=", False)])
        )
        for lead in leads:
            lead.opportunity_code = seq.next_by_code("code.opportunity.crm")

    """

        @api.model_create_multi
        def create(self, vals_list):
            records = super().create(vals_list)
            seq = self.env["ir.sequence"]
            for rec in records.filtered(lambda r: not r.opportunity_code):
                rec.opportunity_code = seq.next_by_code("code.opportunity.crm")

            return records
    """