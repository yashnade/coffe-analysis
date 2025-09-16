# Coffee, Sleep & Health Dataset – Data Visualization

## 📌 Dataset Description
This dataset contains information about **10,000 participants** and explores the relationship between **coffee consumption, sleep patterns, health metrics, and lifestyle habits**.  

| Column                  | Type        | Description |
|--------------------------|------------|-------------|
| ID                      | Integer    | Unique record ID |
| Age                     | Integer    | Age of participant (18–80 years) |
| Gender                  | Categorical| Male, Female, Other |
| Country                 | Categorical| Country of residence (20 countries) |
| Coffee_Intake           | Float      | Daily coffee consumption in cups (0–10) |
| Caffeine_mg             | Float      | Estimated daily caffeine intake (1 cup ≈ 95 mg) |
| Sleep_Hours             | Float      | Average hours of sleep per night (3–10) |
| Sleep_Quality           | Categorical| Poor, Fair, Good, Excellent |
| BMI                     | Float      | Body Mass Index (15–40) |
| Heart_Rate              | Integer    | Resting heart rate (50–110 bpm) |
| Stress_Level            | Categorical| Low, Medium, High |
| Physical_Activity_Hours | Float      | Weekly physical activity (0–15 hours) |
| Health_Issues           | Categorical| None, Mild, Moderate, Severe |
| Occupation              | Categorical| Office, Healthcare, Student, Service, Other |
| Smoking                 | Boolean    | 0 = No, 1 = Yes |
| Alcohol_Consumption     | Boolean    | 0 = No, 1 = Yes |

---

## 📊 Visualizations
The following plots were created using **Seaborn & Matplotlib**:

1. **Gender Distribution** – Countplot of participants by gender.  
2. **Coffee Intake by Gender** – Boxplot showing differences in coffee consumption across genders.  
3. **Sleep Hours by Sleep Quality** – Violin plot showing how sleep quality maps to actual sleep hours.  
4. **Coffee Intake vs Sleep Hours** – Scatterplot exploring caffeine impact on sleep duration.  
5. **Stress Level by Occupation** – Countplot comparing occupations and stress levels.  
6. **Heart Rate by Stress Level** – Boxplot showing heart rate variation across stress categories.  
7. **Physical Activity vs BMI** – Scatterplot analyzing relationship between exercise and BMI.  
8. **Smoking vs Alcohol Consumption** – Countplot of lifestyle habits.  
9. **Correlation Heatmap** – Heatmap of correlations among numeric features.  

---



## 📈 Insights & Observations
From the visualizations, we can draw the following insights:

1. **Coffee & Sleep**  
   - Higher coffee intake is generally associated with **fewer sleep hours**.  
   - Participants consuming more than 6 cups/day averaged poorer sleep quality.  

2. **Gender Differences**  
   - Male participants consumed slightly more coffee than females on average.  
   - Females tended to report **better sleep quality**.  

3. **Stress & Occupation**  
   - Healthcare and Office workers reported **higher stress levels** compared to Students and Service workers.  

4. **Heart Rate & Stress**  
   - Participants with **High Stress Levels** had elevated resting heart rates on average.  

5. **Physical Activity & BMI**  
   - More physically active participants had a **healthier BMI** (inverse relationship).  

6. **Lifestyle Habits**  
   - Smokers frequently overlapped with alcohol consumers.  
   - Non-smokers and non-drinkers reported **better sleep quality**.  

7. **Correlation Highlights**  
   - **Coffee_Intake** and **Caffeine_mg** are strongly correlated (as expected).  
   - **Sleep_Hours** negatively correlates with **Coffee_Intake**.  
   - **BMI** shows moderate correlation with **Health_Issues**.  

---

## 🚀 How to Run
1. Clone this repository.  
2. Create and activate a virtual environment:  
   ```bash
   python3 -m venv env
   source env/bin/activate
