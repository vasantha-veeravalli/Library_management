import streamlit as st
from book import Book

if "library" not in st.session_state:
    st.session_state.library = []

st.title("LIBRARY BOOK MANAGEMENT")

st.subheader("Add a new book")
title  = st.text_input("Enter the title of the book")
author = st.text_input("Enter the author of the book")

if st.button("Add book"):
    if title.strip() == "" or author.strip() == "":
        st.error("Please enter both title and author!")
    else:
        st.session_state.library.append(Book(title, author))
        st.success("The book is added successfully!")

st.subheader("Issue a book")
title_to_issue = st.text_input("Enter the title of the book you want")
borrower = st.text_input("Enter your name")

if st.button("Issue book"):
    found = False
    for book in st.session_state.library:
        if book.title.lower() == title_to_issue.lower():
            found = True
            if book.issue(borrower):
                st.success("Book issued successfully!")
            else:
                st.error("Book already issued.")
            break
    if not found:
        st.error("Book not found!")

st.subheader("Return a book")
title_to_return = st.text_input("Enter the title of the book to be returned")

if st.button("Return book"):
    found = False
    for book in st.session_state.library:
        if book.title.lower() == title_to_return.lower():
            found = True
            if book.return_book():
                st.success("Successfully returned the book!")
            else:
                st.error("Book was not issued.")
            break
    if not found:
        st.error("Book was not found!")

st.subheader("Status of the current books")
for book in st.session_state.library:
    st.write(book.show_status())

st.info(f"Total books: {Book.total_books} | Issued books: {Book.total_issued_books}")
