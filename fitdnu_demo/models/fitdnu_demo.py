from odoo import models, fields, api
from odoo.exceptions import ValidationError

class FitdnuDemo(models.Model):
    _name = 'fitdnu.demo'
    _description = 'FITDNU Demo Model'

    name = fields.Char(
        string='Tên',
        required=True
    )

    code = fields.Char(
        string='Mã',
        required=True
    )

    value = fields.Float(
        string='Giá trị',
        default=0.0
    )

    description = fields.Text(
        string='Mô tả'
    )

    active = fields.Boolean(
        default=True
    )

    _sql_constraints = [
        ('code_unique', 'unique(code)', 'Mã không được trùng!')
    ]

    @api.constrains('value')
    def _check_value(self):
        for rec in self:
            if rec.value < 0:
                raise ValidationError('Giá trị phải >= 0')
