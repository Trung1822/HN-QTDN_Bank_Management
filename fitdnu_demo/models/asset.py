from odoo import models, fields

class FitdnuAsset(models.Model):
    _name = 'fitdnu.asset'
    _description = 'Tài sản'

    name = fields.Char(string='Tên tài sản', required=True)
    code = fields.Char(string='Mã tài sản', required=True)
    purchase_date = fields.Date(string='Ngày mua')
    original_value = fields.Float(string='Nguyên giá', required=True)
    description = fields.Text(string='Mô tả')
