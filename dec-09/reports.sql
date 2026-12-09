
-- =========================================
-- DOCTOR APPOINTMENT BOOKING SYSTEM
-- REPORTS AND AGGREGATE FUNCTIONS
-- =========================================

-- 1. TOTAL PATIENTS

SELECT COUNT(*) AS total_patients
FROM patients;


-- 2. TOTAL DOCTORS

SELECT COUNT(*) AS total_doctors
FROM doctors;


-- 3. TOTAL APPOINTMENTS

SELECT COUNT(*) AS total_appointments
FROM appointments;


-- 4. AVERAGE CONSULTATION FEE

SELECT AVG(consultation_fee) AS average_fee
FROM doctors;


-- 5. MINIMUM AND MAXIMUM CONSULTATION FEE

SELECT
    MIN(consultation_fee) AS minimum_fee,
    MAX(consultation_fee) AS maximum_fee
FROM doctors;


-- 6. TOTAL CONSULTATION VALUE
-- BASED ON COMPLETED APPOINTMENTS

SELECT
    SUM(d.consultation_fee) AS completed_consultation_value
FROM appointments a
JOIN doctors d
ON a.doctor_id = d.doctor_id
WHERE a.status = 'COMPLETED';


-- 7. APPOINTMENTS PER DOCTOR

SELECT
    d.name AS doctor_name,
    COUNT(a.appointment_id) AS total_appointments
FROM doctors d
LEFT JOIN appointments a
ON d.doctor_id = a.doctor_id
GROUP BY d.doctor_id, d.name;


-- 8. APPOINTMENTS BY STATUS

SELECT
    status,
    COUNT(*) AS total
FROM appointments
GROUP BY status;


-- 9. DOCTORS HAVING MORE THAN ONE APPOINTMENT

SELECT
    d.name,
    COUNT(a.appointment_id) AS total_appointments
FROM doctors d
JOIN appointments a
ON d.doctor_id = a.doctor_id
GROUP BY d.doctor_id, d.name
HAVING COUNT(a.appointment_id) > 1;


-- 10. APPOINTMENTS BY SPECIALIZATION

SELECT
    d.specialization,
    COUNT(a.appointment_id) AS total_appointments
FROM doctors d
LEFT JOIN appointments a
ON d.doctor_id = a.doctor_id
GROUP BY d.specialization
ORDER BY total_appointments DESC;


-- 11. PATIENTS WITH MULTIPLE APPOINTMENTS

SELECT
    p.name,
    COUNT(a.appointment_id) AS total_appointments
FROM patients p
JOIN appointments a
ON p.patient_id = a.patient_id
GROUP BY p.patient_id, p.name
HAVING COUNT(a.appointment_id) > 1;


-- 12. DAILY APPOINTMENT REPORT

SELECT
    s.slot_date,
    COUNT(a.appointment_id) AS total_appointments
FROM appointments a
JOIN slots s
ON a.slot_id = s.slot_id
GROUP BY s.slot_date
ORDER BY s.slot_date;


-- 13. DOCTOR-WISE CONSULTATION VALUE

SELECT
    d.name AS doctor_name,
    COUNT(a.appointment_id) AS total_appointments,
    SUM(d.consultation_fee) AS consultation_value
FROM doctors d
JOIN appointments a
ON d.doctor_id = a.doctor_id
WHERE a.status = 'COMPLETED'
GROUP BY d.doctor_id, d.name;
