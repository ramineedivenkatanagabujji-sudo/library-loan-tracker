import os
from pathlib import Path
import sqlite3
import streamlit as st
from tracker import run

st.set_page_config(page_title='Library Loan Tracker', page_icon='📚', layout='wide')
DB = os.environ.get('LOAN_DB', str(Path(__file__).with_name('loans.db')))
st.title('📚 Library Loan Tracker')
st.caption('College library • circulation desk prototype')
st.info('Public demonstration: use fictional book and member IDs only. Records are shared among visitors and may reset when the host replaces its storage.')

def execute(action, book=None, member=None):
    try:
        st.success(run(DB, action, book, member))
    except ValueError as error:
        st.error(str(error))
    except sqlite3.Error:
        st.error('Storage unavailable. Please try again.')

left, right = st.columns(2)
with left:
    st.subheader('Borrow a book')
    with st.form('borrow'):
        book = st.text_input('Book copy ID', placeholder='B1')
        member = st.text_input('Member ID', placeholder='M1')
        if st.form_submit_button('Borrow book', use_container_width=True):
            execute('borrow', book, member)
with right:
    st.subheader('Return a book')
    with st.form('return'):
        returned = st.text_input('Book copy ID to return', placeholder='B1')
        if st.form_submit_button('Return book', use_container_width=True):
            execute('return', returned)

with st.expander('Sample data and ID rules'):
    st.write('Try B1 / M1, B2 / M2 or B3 / M3. IDs must use 1–20 uppercase ASCII letters, digits or hyphens.')
    if st.button('Load sample loans B2 and B3'):
        for b, m in [('B2', 'M2'), ('B3', 'M3')]:
            execute('borrow', b, m)

st.divider()
st.subheader('Active loans')
st.button('Refresh records')
try:
    result = run(DB, 'list')
    rows = [] if result == 'No active loans' else [dict(zip(('Book copy ID', 'Member ID'), line.split())) for line in result.splitlines()]
    st.metric('Books currently on loan', len(rows))
    if rows:
        st.dataframe(rows, hide_index=True, use_container_width=True)
    else:
        st.info('No active loans')
except sqlite3.Error:
    st.error('Storage unavailable. Please try again.')
