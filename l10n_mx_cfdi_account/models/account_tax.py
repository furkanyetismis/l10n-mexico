from odoo import models


class AccountTax(models.Model):
    _inherit = "account.tax"

    def extract_l10n_mx_tax_code(self):
        self.ensure_one()
        # l10n_mx stores ISR and IEPS on the tax, the name is only a fallback
        if self.l10n_mx_tax_type in ("isr", "ieps"):
            return self.l10n_mx_tax_type.upper()
        if "ISR" in self.name:
            return "ISR"
        elif "IEPS" in self.name:
            return "IEPS"
        else:
            return "IVA"

    def extract_is_retention(self):
        self.ensure_one()
        # Odoo defines a withholding as a tax with a negative amount
        return self.amount < 0 or "RET" in self.name
