Crop Recommendation System – Extended Version
---
Project Overview
---

The Crop Recommendation System – Extended Version is an advanced machine learning based web application that not only recommends the most suitable crop based on soil and weather conditions, but also provides additional agricultural guidance such as sowing time, harvesting time, and multilingual support.

This project represents a significant extension of a basic crop recommendation system, making it more informative, user friendly, and practical for real world agricultural use.

Motivation
--

Basic crop recommendation systems only predict the crop name, which is often not sufficient for farmers and users.
This extended version was developed to provide more complete guidance after prediction, helping users understand when to sow and harvest the recommended crop, and allowing access in multiple languages.

New Features Added in This Extended Version
----

1.This extended version includes several new features that were not present in the basic implementation.

2.The system now supports multiple languages, allowing users to interact with the application in different regional languages.

3.Along with the predicted crop name, the system displays sowing time information to guide users on the appropriate planting period.

4.Harvesting time details are also provided so that users know when the crop is ready for harvest.

5.The application structure has been improved to handle additional data related to crops, making the system easier to extend further.

6.The user interface has been enhanced to clearly present prediction results and related agricultural information.

Technologies Used
---

Python,
Flask,
NumPy,
Pandas,
Scikit learn,
HTML and CSS,

Input Parameters
---

The application requires the following input values from the user.

Nitrogen (N),
Phosphorus (P),
Potassium (K),
Temperature,
Humidity,
pH value,
Rainfall

System Workflow
---

1.The user enters soil and weather values through the web interface.

2.The input data is validated and preprocessed using feature scaling techniques.

3.The trained machine learning model predicts the most suitable crop.

4.Additional information such as sowing time and harvesting time is fetched for the predicted crop.

5.The results are displayed in the selected language on the result page.

Output
---

After submission, the application displays the recommended crop name along with its sowing time and harvesting time.
All output information is shown in the language selected by the user, improving accessibility and usability.

How to Run the Project
---

1.Open the project folder in Visual Studio Code.

2.Open a new terminal inside the editor.

3.Ensure Python is installed on the system.

4.Install the required libraries using the command below.

5.pip install flask numpy pandas scikit-learn

6.Run the application using the command shown below.

python app.py
--

A local server address will appear in the terminal.

Open the address in a web browser to use the application.

Key Learnings from the Extension
--

This project improved understanding of extending machine learning applications beyond basic predictions by integrating additional domain knowledge, multilingual support, and enhanced user experience using Flask.

Note
--

This project may require compatible versions of NumPy and Scikit learn since the machine learning model was trained using specific library versions.
