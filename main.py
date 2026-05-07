from pyscript import display, document
import numpy as np
import matplotlib.pyplot as plt
from dataclasses import dataclass
import random

@dataclass
class Classmate:
    name: str
    section: str
    favorite_subject: str

    def __str__(self):
        return f"{self.name} | {self.section} | {self.favorite_subject}"

name_pool = [
    "Carriena",
    "Lorenzo",
    "Sasha",
    "Michael",
    "Liam",
    "Miko",
    "Matthew",
    "Alfiona",
    "Cas",
    "Rafa",
    "Sammy",
    "David",
]

section_pool = ["SAPPHIRE 10"]
subject_pool = ["Science", "Math", "English", "SS", "ICT", "Music and ARTS"]

random.shuffle(name_pool)
classmates = [
    Classmate(name_pool[i], random.choice(section_pool), random.choice(subject_pool))
    for i in range(5)
]

# NumPy Arrays for data
days_array = np.array(['Mon', 'Tue', 'Wed', 'Thu', 'Fri'])
absences_array = np.zeros(5)


def show_message(element_id, text, status='success'):
    element = document.getElementById(element_id)
    if not element:
        return
    element.innerHTML = text
    # Keep existing classes (like `message`) and just add status
    element.className = f'message {status}'



def render_classmates():
    class_list = document.getElementById('class-list')
    if not class_list:  # Element doesn't exist on this page
        return
    
    class_list.innerHTML = ''

    if not classmates:
        li = document.createElement('li')
        li.textContent = 'No classmates added yet.'
        class_list.appendChild(li)
        return

    for mate in classmates:
        li = document.createElement('li')
        li.textContent = str(mate)
        class_list.appendChild(li)


def add_classmate(event=None):
    name_elem = document.getElementById('name')
    if not name_elem:  # Element doesn't exist on this page
        return
    
    name = name_elem.value.strip()
    section = document.getElementById('section').value.strip()
    favorite_subject = document.getElementById('favorite_subject').value.strip()

    if not name or not section or not favorite_subject:
        show_message('class-message', 'Please complete all fields before adding.', 'error')
        return

    classmates.append(Classmate(name, section, favorite_subject))
    render_classmates()
    show_message('class-message', 'Classmate added successfully.', 'success')
    document.getElementById('classmate-form').reset()


def show_classmates(event=None):
    class_msg = document.getElementById('class-message')
    if not class_msg:  # Element doesn't exist on this page
        return
    render_classmates()
    show_message('class-message', 'Class list displayed.', 'success')


def submit_attendance(e):
    e.preventDefault()

    day_select = document.getElementById('day-select')
    if not day_select:  # Element doesn't exist on this page
        return
    
    absences_input = document.getElementById('absences-input')

    day = day_select.value
    try:
        absences = int(absences_input.value or 0)
    except ValueError:
        absences = 0

    if day and 0 <= absences <= 50:
        day_index = {
            'Monday': 0,
            'Tuesday': 1,
            'Wednesday': 2,
            'Thursday': 3,
            'Friday': 4,
        }[day]
        absences_array[day_index] = absences
        generate_line_graph()
        show_message(
            'attendance-message',
            f"✅ Submitted {day}: {absences} absences<br>📊 Current data: {absences_array.tolist()}<br>📈 Total absences: {absences_array.sum()}",
            'success',
        )
        day_select.value = ''
        absences_input.value = ''
    else:
        show_message('attendance-message', '❌ Please select day (Mon-Fri) and valid absences (0-50)', 'error')


def generate_line_graph():
    try:
        graph_container = document.getElementById('graph-container')
        if not graph_container:  # Element doesn't exist on this page
            return
        graph_container.innerHTML = ''

        plt.figure(figsize=(10, 6))
        plt.plot(
            days_array,
            absences_array,
            marker='o',
            linewidth=3,
            markersize=10,
            color='#4299e1',
            markerfacecolor='#3182ce',
            markeredgecolor='white',
            markeredgewidth=2,
        )

        for i, value in enumerate(absences_array):
            plt.text(i, value + 0.3, f'{int(value)}', ha='center', va='bottom', fontweight='bold', fontsize=12)

        plt.title(
            'ICT 10 Weekly Absences - LINE GRAPH\n(NumPy Arrays + Matplotlib)',
            fontsize=18,
            fontweight='bold',
            pad=20,
        )
        plt.ylabel('Number of Absences', fontsize=14)
        plt.xlabel('Days of the Week', fontsize=14)
        plt.grid(True, alpha=0.3)
        plt.ylim(-1, max(absences_array.max(), 5) * 1.2)
        plt.xticks(rotation=45)
        plt.tight_layout()

        display(plt.gcf(), target='graph-container', append=False)
    except Exception as err:
        show_message('attendance-message', f'❌ Graph error: {err}', 'error')

if document.getElementById('class-list'):
    render_classmates()

if document.getElementById('add-btn'):
    document.getElementById('add-btn').addEventListener('click', add_classmate)
if document.getElementById('show-btn'):
    document.getElementById('show-btn').addEventListener('click', show_classmates)
