from flask_wtf import FlaskForm
from wtforms import IntegerField
from wtforms import StringField
from wtforms import DateField
from wtforms import TextAreaField
from wtforms import BooleanField

from wtforms.validators import DataRequired

class CalculatorForm(FlaskForm):
    number1 = IntegerField('number1', validators=[DataRequired()])
    number2 = IntegerField('number2', validators=[DataRequired()])

class createAssessmentForm(FlaskForm):
    title = StringField('Title', validators=[DataRequired()])
    moduleCode = StringField('moduleCode', validators=[DataRequired()])
    deadline = DateField('deadline', validators=[DataRequired()])
    description = TextAreaField('description', validators=[DataRequired()])

class completeForm(FlaskForm):
    id = StringField('id', validators=[DataRequired()])
    completed = BooleanField('completed', validators=[DataRequired()])
