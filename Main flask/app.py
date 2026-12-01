
from flask import Flask, render_template, request, redirect, url_for, session
from datetime import timedelta
import os

app = Flask(__name__)

# Use an environment variable for your secret key
app.secret_key = os.environ.get("SECRET_KEY", "local-development-key")

# Session settings
app.permanent_session_lifetime = timedelta(days=30)


@app.route('/')
def check():

    if session.get('done') == 'yes':
        return redirect(url_for('home'))

    return render_template('OTS.html')


@app.route('/save', methods=['POST'])
def save():

    days = {}

    for i in range(1, 6):

        day = request.form.get(f'day{i}', '').strip().lower()

        activities = {}

        for j in range(1, 10):

            activity = request.form.get(
                f'day{i}_a{j}', ''
            ).strip()

            activities[f'a{j}'] = activity

        if day:
            days[day] = activities

    session['days'] = days
    session['done'] = 'yes'
    session.permanent = True

    return redirect(url_for('home'))


@app.route('/home')
def home():

    days = session.get('days', {})

    return render_template(
        'home.html',
        days=days
    )


@app.route('/replace', methods=['POST'])
def replace():

    days = session.get('days', {})

    # Get the two day names
    previous_name = request.form.get(
        'previous_day', ''
    ).strip().lower()

    current_name = request.form.get(
        'current_day', ''
    ).strip().lower()

    # Retrieve activities
    previous_day = days.get(previous_name)
    current_day = days.get(current_name)

    # Check whether both days exist
    if previous_day is None or current_day is None:

        return render_template(
            'replace.html',
            common=[],
            discard=[],
            error="One or both day names were not found."
        )

    # Remove empty activities
    previous_values = [
        v for v in previous_day.values() if v
    ]

    current_values = [
        v for v in current_day.values() if v
    ]

    common = []
    discard = []

    # Find common and discarded activities
    for activity in previous_values:

        if activity in current_values:

            if activity not in common:
                common.append(activity)

        else:

            if activity not in discard:
                discard.append(activity)

    for activity in current_values:

        if activity not in previous_values:

            if activity not in discard:
                discard.append(activity)

    return render_template(
        'replace.html',
        common=common,
        discard=discard
    )


if __name__ == '__main__':

    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True
    )
