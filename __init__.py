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
from . import models


def assign_missing_opportunity_codes_post_init(env):
    """Assign sequences to existing records after module installation."""
    env = env(su=True)
    env["crm.lead"].with_context(active_test=False)._assign_missing_opportunity_codes()
