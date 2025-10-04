import streamlit as st

# st.title('💍 Wedding Expense Tracker')


st.markdown(
    """
    <style>
    .stApp {
        background-image: url("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRsb5GBGMx65C3iT4IPPF8RUbaa6Bt1gL_b2g&s");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
    }
    </style>
    """,
    unsafe_allow_html=True
)



if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "budget" not in st.session_state:
    st.session_state.budget = 0
if "expenses" not in st.session_state:
    st.session_state.expenses = {}


#  Login Page
def login():
    st.subheader('🙎🏻‍♂️ Login Page')
    user_name = st.text_input("Username")
    password = st.text_input('Password', type="password")

    if st.button('Login'):
        if user_name == 'sikha' and password == '12345':
            st.session_state.logged_in = True
            st.success('✅ Login successful!')
        else:
            st.error("❌ Invalid username or password")


# Dashboard
def dashboard():
    st.title("Wedding Budget Planner")
    # st.markdown(
    #     "<h1 style='text-align: center; color: brown;'>💍 Wedding Expense Tracker</h1>",
    #     unsafe_allow_html=True
    # )

# Budget
    budget = st.number_input(
        "Enter the total wedding budget",min_value=0,step=1000)

    if st.button("Save Budget"):
        st.session_state.budget = budget
        st.success(f'💵 Wedding budget set to {budget}')


    col1, col2, col3 , col4 = st.columns(4,gap="large")

 # Add Expense
    with col1:
        st.subheader("Add Expense")
        add_category = st.selectbox(
            'Select category',
            ['venue', 'photography &videography', 'food', 'makeup'])

        add_amount = st.number_input("Enter the amount", min_value=0, step=1000)
        if st.button("Add"):
            # if add_category in st.session_state.expenses:
            #     st.session_state.expenses[add_category] += add_amount
            # else:
           st.session_state.expenses[add_category] = add_amount
        st.success(f"✅ {add_amount} added to {add_category}")

 #  Add Category Section

    with col2:
        st.subheader("Add Category")

        new_category = st.text_input("Enter new category name")
        new_amount = st.number_input("Enter amount for this category", min_value=0, step=1000)


        if st.button("💾 Save "):
            # if new_category and new_category not in st.session_state.expenses:
            if new_category not  in st.session_state.expenses:
                st.session_state.expenses[new_category] = new_amount
                st.success(f"✅ New category '{new_category}' added with amount {new_amount}")
            # elif new_category in st.session_state.expenses:
            else:
                st.warning("⚠️ Category already exists!")
            # else:
            #     st.error("❌ Please enter a valid category name.")

#  Update Expense
    with col3:
        st.subheader("Update Expense")
        if st.session_state.expenses:
            update_category = st.selectbox(
                'Choose category to update', st.session_state.expenses.keys())


            update_amount = st.number_input("Enter new amount", min_value=0, step=1000)

            if st.button("Update"):
                st.session_state.expenses[update_category] = update_amount
                st.info(f"🔄 {update_category} updated to {update_amount}")
        else:
            st.info("🛈 No categories available to update")

 #  Delete Expense
    with col4:
        st.subheader("Delete Expense")
        delete_category = st.selectbox(
            'Choose category to delete',st.session_state.expenses.keys())


        if st.button("Delete"):
            if delete_category in st.session_state.expenses:
                del st.session_state.expenses[delete_category]
                st.success(f"🗑️ {delete_category} removed")
            else:
                st.warning(f"⚠️ {delete_category} not found")


# summary in table

    st.subheader("📊 Expense Summary")
    if st.session_state.expenses:
        st.dataframe(
                [{"Category": cat, "Amount": amt} for cat, amt in st.session_state.expenses.items()]
            )

        used_amount = sum(st.session_state.expenses.values())
        remaining_amount = st.session_state.budget - used_amount

        st.write(f"💸 Total Spent: {used_amount}")
        st.write(f"💵 Remaining Budget: {remaining_amount}")

        if used_amount < st.session_state.budget:
            st.info("✅ Expenses are under budget")
        elif used_amount == st.session_state.budget:
            st.info("🎯 Exact value as the budget")
        else:
            st.warning(f"⚠️ Over budget by {used_amount-st.session_state.budget}")
    else:
        st.info("ℹ️ No expenses added yet.")


# barchart

    st.bar_chart(st.session_state.expenses)


if st.session_state.logged_in:
    dashboard()
else:
    login()










