# -*- coding: utf-8 -*-
"""
Created on Wed Nov 19 13:45:11 2025

@author: LENEVO X250
"""

import streamlit as st

st.set_page_config(page_title='Cab Ride App', layout='wide')

tabs = st.tabs(["Home", "Negotiate Fare", "Invite Friends", "Fare Split", "Driver Summary"])

with tabs[0]:
    st.header("Home Screen")
    st.image("images/home_screen.png", caption="Home screen with search and navigation")
    st.write("Find cabs, view account options, and recent destinations.")

with tabs[1]:
    st.header("Price Negotiation")
    st.image("images/negotiation.png", caption="Negotiate fare with a driver")
    st.write("Chat and propose price offers for your ride.")

with tabs[2]:
    st.header("Invite Friends")
    st.image("images/invite_friends.png", caption="Invite friends to join your ride")
    st.write("Send and manage ride invitations.")

with tabs[3]:
    st.header("Fare Split")
    st.image("images/fare_split.png", caption="View route and fare breakdown")
    st.write("Automatic fare calculation based on drop-off and kilometers.")

with tabs[4]:
    st.header("Driver Payment")
    st.image("images/driver_summary.png", caption="Driver payment and feedback summary")
    st.write("Trip details, payment received, and ratings.")