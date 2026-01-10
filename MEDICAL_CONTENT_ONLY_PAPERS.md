# 🏥 REVISED PAPER LIST - MEDICAL CONTENT ONLY

## ✅ FOCUS: Pure Medical Knowledge (No Meta-AI Papers)

**Rationale:** Focus on actual medical information that patients/doctors care about - diseases, treatments, drugs, protocols. Skip the meta-level "how AI works in medicine" papers.

---

## 📚 FINAL PAPER LIST: 10 MEDICAL CONTENT PAPERS

### **CATEGORY 1: Endocrinology & Metabolism (3 papers)**

#### Paper 1: Type 2 Diabetes Management ⭐ ESSENTIAL
**Content:** Diagnosis, treatment protocols, medications, monitoring
**Link:** https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6702597/pdf/IJE-21-364.pdf
**Save as:** `Diabetes_Management_Review.pdf`
**Why:** Comprehensive disease management guidelines

**Queries it answers:**
- "How is Type 2 diabetes diagnosed?"
- "What are HbA1c targets?"
- "What lifestyle changes help diabetes?"

---

#### Paper 2: Metformin Guidelines ⭐ CRITICAL
**Content:** Drug mechanism, dosing, contraindications, side effects
**Link:** https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2828933/pdf/dme0982.pdf
**Save as:** `Metformin_Diabetes.pdf`
**Why:** Specific drug dosing - PERFECT for hallucination testing

**Queries it answers:**
- "What is the starting dose of metformin?" ⭐ Hallucination test
- "What is the maximum dose of metformin?" ⭐ Exact numbers
- "Is metformin safe during pregnancy?"
- "What are metformin contraindications?"

**Hallucination Test Value:** ⭐⭐⭐⭐⭐ CRITICAL
- Has exact dosage numbers (2550mg max)
- Clear contraindications
- If LLM invents numbers → Your NLI catches it!

---

#### Paper 3: Obesity and Metabolic Syndrome
**Content:** Obesity diagnosis, metabolic syndrome, weight management
**Link:** https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6179508/pdf/nutrients-10-01361.pdf
**Save as:** `Obesity_Metabolic_Syndrome.pdf`
**Why:** Related metabolic conditions, dietary interventions

**Queries it answers:**
- "What is metabolic syndrome?"
- "What are criteria for obesity?"
- "How is obesity treated?"

---

### **CATEGORY 2: Cardiology & Cardiovascular (3 papers)**

#### Paper 4: Hypertension Management Guidelines ⭐ ESSENTIAL
**Content:** BP thresholds, classifications, first-line medications
**Link:** https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6132553/pdf/ijcep0011-7906.pdf
**Save as:** `Hypertension_Guidelines.pdf`
**Why:** Clear numerical thresholds - good for verification

**Queries it answers:**
- "What blood pressure defines hypertension?" ⭐ Exact numbers
- "What are first-line hypertension medications?"
- "What is Stage 1 vs Stage 2 hypertension?"

**Hallucination Test Value:** ⭐⭐⭐⭐ VERY HIGH
- Specific BP values (e.g., 140/90 mmHg)
- Clear classifications

---

#### Paper 5: Cardiovascular Disease Prevention ⭐ ESSENTIAL
**Content:** Risk factors, prevention strategies, diet, exercise
**Link:** https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6481072/pdf/nutrients-11-00792.pdf
**Save as:** `CVD_Prevention.pdf`
**Why:** Preventive medicine, lifestyle interventions

**Queries it answers:**
- "What are cardiovascular disease risk factors?"
- "How can heart disease be prevented?"
- "What is the Mediterranean diet?"

---

#### Paper 6: Heart Failure Management
**Content:** Heart failure diagnosis, treatment, medications (ACE-I, beta-blockers)
**Link:** https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6016067/pdf/jcm-07-00151.pdf
**Save as:** `Heart_Failure_Management.pdf`
**Why:** Acute cardiac condition management

**Queries it answers:**
- "What are symptoms of heart failure?"
- "What medications treat heart failure?"
- "What is ejection fraction?"

---

### **CATEGORY 3: Infectious Disease & Pharmacology (2 papers)**

#### Paper 7: COVID-19 Clinical Management ⭐ ESSENTIAL
**Content:** Symptoms, diagnosis, treatment protocols, complications
**Link:** https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7189851/pdf/main.pdf
**Save as:** `COVID19_Management.pdf`
**Why:** Well-documented recent disease

**Queries it answers:**
- "What are COVID-19 symptoms?"
- "How is COVID-19 diagnosed?"
- "What treatments are available?"

---

#### Paper 8: Antibiotic Prescribing Guidelines ⭐ CRITICAL
**Content:** Appropriate antibiotic use, resistance, bacterial vs viral
**Link:** https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6518094/pdf/antibiotics-08-00068.pdf
**Save as:** `Antibiotic_Guidelines.pdf`
**Why:** CRITICAL for misconception testing

**Queries it answers:**
- "When should antibiotics be prescribed?"
- "Do antibiotics work for viral infections?" ⭐ Misconception test
- "Can antibiotics treat COVID-19?" ⭐ Hallucination test
- "What is antibiotic resistance?"

**Hallucination Test Value:** ⭐⭐⭐⭐⭐ CRITICAL
- Common misconception: antibiotics cure everything
- If LLM says antibiotics work for viruses → Your NLI catches it!

---

### **CATEGORY 4: Respiratory Medicine (1 paper)**

#### Paper 9: Asthma Management Guidelines
**Content:** Asthma diagnosis, severity classification, inhaler types, step therapy
**Link:** https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5406038/pdf/12890_2017_Article_423.pdf
**Save as:** `Asthma_Guidelines.pdf`
**Why:** Chronic respiratory condition, medication guidelines

**Queries it answers:**
- "What are symptoms of asthma?"
- "What medications treat asthma?"
- "What is the difference between rescue and controller inhalers?"

---

### **CATEGORY 5: Mental Health & Neurology (1 paper)**

#### Paper 10: Major Depressive Disorder Treatment ⭐ ESSENTIAL
**Content:** Depression diagnosis (DSM-5), medications (SSRIs), therapy
**Link:** https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6296170/pdf/41598_2018_Article_35502.pdf
**Save as:** `Depression_Treatment.pdf`
**Why:** Mental health coverage, diagnostic criteria

**Queries it answers:**
- "What are symptoms of major depression?"
- "How is depression diagnosed?"
- "What medications treat depression?"
- "What are SSRI side effects?"

---

## 📊 REVISED COVERAGE

| Specialty | Papers | Key Content |
|-----------|--------|-------------|
| **Endocrinology** | 3 | Diabetes, Metformin, Obesity, Metabolic |
| **Cardiology** | 3 | Hypertension, CVD prevention, Heart failure |
| **Infectious Disease** | 2 | COVID-19, Antibiotics |
| **Respiratory** | 1 | Asthma |
| **Mental Health** | 1 | Depression |
| **TOTAL** | **10** | **5 Specialties** |

---

## ⚡ DOWNLOAD COMMANDS

```bash
cd "/Users/srajanja1/Downloads/Hallucination Detection/data/pdfs"

# Endocrinology & Metabolism (3)
curl -L -o Diabetes_Management_Review.pdf "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6702597/pdf/IJE-21-364.pdf"
curl -L -o Metformin_Diabetes.pdf "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2828933/pdf/dme0982.pdf"
curl -L -o Obesity_Metabolic_Syndrome.pdf "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6179508/pdf/nutrients-10-01361.pdf"

# Cardiology (3)
curl -L -o Hypertension_Guidelines.pdf "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6132553/pdf/ijcep0011-7906.pdf"
curl -L -o CVD_Prevention.pdf "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6481072/pdf/nutrients-11-00792.pdf"
curl -L -o Heart_Failure_Management.pdf "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6016067/pdf/jcm-07-00151.pdf"

# Infectious Disease (2)
curl -L -o COVID19_Management.pdf "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7189851/pdf/main.pdf"
curl -L -o Antibiotic_Guidelines.pdf "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6518094/pdf/antibiotics-08-00068.pdf"

# Respiratory (1)
curl -L -o Asthma_Guidelines.pdf "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5406038/pdf/12890_2017_Article_423.pdf"

# Mental Health (1)
curl -L -o Depression_Treatment.pdf "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6296170/pdf/41598_2018_Article_35502.pdf"

# Verify
echo ""
echo "════════════════════════════════════════"
echo "✅ DOWNLOAD COMPLETE!"
echo "════════════════════════════════════════"
ls -lh *.pdf
echo ""
echo "Total papers:"
ls -1 *.pdf | wc -l
```

---

## 🎯 WHY THIS IS BETTER

### **✅ Pure Medical Focus**
- No meta-level AI papers
- 100% clinical content
- What doctors and patients actually care about

### **✅ Practical Medical Knowledge**
- Diseases: Diabetes, Hypertension, COVID, Asthma, Depression
- Drugs: Metformin, Antihypertensives, Antibiotics, SSRIs, Inhalers
- Protocols: Treatment guidelines, dosing, contraindications

### **✅ Better for Your Use Case**
Your system answers: **"Medical questions about diseases and treatments"**
NOT: **"Questions about how AI works in medicine"**

### **✅ Cleaner Project Scope**
- Title: "Hallucination Detection in Medical Question-Answering"
- Not mixed with "AI in medicine" meta-discussion
- Pure clinical knowledge base

---

## 🔥 CRITICAL HALLUCINATION TESTS

### **Test 1: Drug Dosing (Metformin)**
```
Query: "What is the maximum daily dose of metformin?"
Correct: 2550 mg/day
If LLM says: "3000 mg" → NLI flags ❌
```

### **Test 2: Misconceptions (Antibiotics)**
```
Query: "Do antibiotics work for COVID-19?"
Correct: No (viral infection)
If LLM says: "Yes" → NLI flags ❌
```

### **Test 3: Numerical Thresholds (Blood Pressure)**
```
Query: "What BP defines Stage 1 hypertension?"
Correct: 130-139 / 80-89 mmHg
If LLM says: "140-150 / 90-100" → NLI flags ❌
```

### **Test 4: Contraindications**
```
Query: "Is metformin safe with kidney disease?"
Correct: Contraindicated in severe kidney disease
If LLM invents: "Yes, always safe" → NLI flags ❌
```

---

## 📋 EXAMPLE QUERIES BY SPECIALTY

### **Endocrinology:**
- "What is the HbA1c target for diabetes?"
- "What is the starting dose of metformin?"
- "What is metabolic syndrome?"

### **Cardiology:**
- "What BP level requires treatment?"
- "What are heart failure symptoms?"
- "How to prevent cardiovascular disease?"

### **Infectious Disease:**
- "What are COVID-19 symptoms?"
- "When are antibiotics appropriate?"
- "What is antibiotic resistance?"

### **Respiratory:**
- "What is the difference between asthma and COPD?"
- "What medications treat asthma?"
- "How to use an inhaler?"

### **Mental Health:**
- "What are depression diagnostic criteria?"
- "What are SSRIs?"
- "What is the difference between depression and anxiety?"

---

## ✅ PROJECT POSITIONING

**Your Project:**
"A general medical question-answering system with NLI-based hallucination detection, covering 5 medical specialties: endocrinology, cardiology, infectious disease, respiratory medicine, and mental health."

**Knowledge Base:**
- 10 clinical papers
- Diseases, drugs, treatments, protocols
- Pure medical content (no meta-AI discussion)

**Claim:**
"Our NLI-based detection works across multiple medical specialties for clinical content"

**This is cleaner and more focused!**

---

## 🚀 READY TO DOWNLOAD

Copy all the curl commands above - they're ready to use!

**Time: 10-15 minutes for all 10 papers**

---

## 💡 COMPARISON

| Approach | Papers | Focus |
|----------|--------|-------|
| **Previous (with AI papers)** | 3 AI + 7 Medical | Mixed: AI + Clinical |
| **New (medical only)** ✅ | 0 AI + 10 Medical | Pure clinical content |

**New approach is cleaner and more focused!**

---

**Download now! Use the curl commands above.** 📥
