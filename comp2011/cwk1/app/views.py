from flask import render_template, flash
from app import app, db
from .forms import CalculatorForm
from .forms import createAssessmentForm
from .forms import completeForm

from .models import Assessment

@app.route('/')
def index():
    user = {'name': 'Jibran Raja'}
    assessments = Assessment.query.all()
    return render_template('index.html', title='Simple template example', user=user, assessments=assessments)

@app.route('/createAssessment', methods=['GET', 'POST'])
def createAssessment():
    form = createAssessmentForm()
    user = {'name': 'Jibran Raja'}
    if form.validate_on_submit():
        p = Assessment(Title=form.title.data, moduleCode=form.moduleCode.data,deadline=form.deadline.data, description=form.description.data, completed=False)
        db.session.add(p)
        db.session.commit()
        flash('Succesfully received form data')
    return render_template('createAssessment.html', title='Simple template example', user=user, form = form)

@app.route('/fruit')
def displayFruit():
    fruits = ["Apple", "Banana", "Orange", "Kiwi"]
    return render_template("fruit.html",fruits=fruits)


@app.route('/calculator', methods=['GET', 'POST'])
def calculator():
    form = CalculatorForm()
    if form.validate_on_submit():
        flash('Succesfully received form data. %s + %s  = %s'%(form.number1.data, form.number2.data, form.number1.data+form.number2.data))
    return render_template('calculator.html',
                           title='Calculator',
                           form=form)


@app.route('/completed')
def completedAssessments():
    assessments = Assessment.query.all()
    return render_template("completed.html", assessments=assessments)

@app.route('/uncompleted')
def uncompletessessment():
    assessments = Assessment.query.all()
    form = completeForm()
    if form.validate_on_submit():
        assessment=Assessment.query.get(id=form.id.data)
        assessment.completed = True
        # update
        # commit
        db.session.add(assessment)
        db.session.commit()
        p = Assessment(completed = True)
        db.session.add(p)
        db.session.commit()
    return render_template("uncompleted.html", assessments=assessments, form=form)