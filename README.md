SmartAssist – Ethoc Support Chatbot

SmartAssist is an AI-powered support assistant built to help users navigate the Ethoc platform, resolve common issues, and understand how to use site features. It guides users through posting businesses, browsing categories, managing accounts, and troubleshooting.

Features

	•	Answers common “How do I…?” questions
	•	Guides users through Ethoc site navigation
	•	Explains how to post, edit, or remove a business
	•	Helps users understand categories and subcategories
	•	Explains communities (U.S. states only)
	•	Provides account help (login, signup, password reset)
	•	Troubleshoots common site issues
	•	AI/NLP-based intent understanding

What the Chatbot Does

SmartAssist helps with:
	•	Browsing or searching within a U.S. state
	•	Understanding categories and subcategories
	•	Choosing the correct community
	•	How to add or update a listing
	•	Using profile settings
	•	Reporting issues or bugs
	•	FAQ (reviews, maps, filters, etc.)

It does NOT provide:
	•	Business owner names
	•	Personal or private information
	•	External business data
	•	Anything outside the Ethoc help scope

Example User Questions

	•	How do I post a business on Ethoc?
	•	How do I choose the right category?
	•	What is a subcategory?
	•	What are communities and how do they work?
	•	Why isn’t my business showing up?
	•	How do I reset my password?
	•	How do I find businesses in Florida?
	•	How do I report a problem with the website?

Tech Stack

Frontend:
	•	React or Flutter Web
	•	Chat UI component
	•	Axios or Fetch API

Backend:
	•	Node.js/Express or Python FastAPI
	•	Chatbot response API
	•	Intent routing
	•	Ethoc knowledge base

AI/NLP:
	•	TensorFlow or Keras intent model
	•	Custom tokenizer
	•	Label encoder
	•	FAQ response logic

Project Structure

/smartassist
backend/
model/
intents/
routes/
server.js or main.py
frontend/
components/
App.js
README.md
config/

API Example

POST /chatbot

Request:
{
“message”: “How do I add my business on Ethoc?”
}

Purpose

SmartAssist improves the Ethoc user experience by:
	•	Reducing confusion
	•	Automating common support questions
	•	Guiding new users
	•	Providing instant 24/7 help
	•	Improving onboarding and usability
