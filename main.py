<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>4-Year GPA Calculator</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        /* Custom styles for better readability and aesthetics */
        body {
            font-family: 'Inter', sans-serif;
            background-color: #f0f4f8; /* Light blue-gray background */
            display: flex;
            justify-content: center;
            align-items: flex-start; /* Align to top to prevent content overflow */
            min-height: 100vh;
            padding: 20px;
        }
        .container {
            background-color: #ffffff; /* White background for the main container */
            border-radius: 1rem; /* More rounded corners */
            box-shadow: 0 10px 25px rgba(0, 0, 0, 0.1); /* Soft shadow */
            padding: 2.5rem;
            max-width: 1200px; /* Wider container for better layout */
            width: 100%;
        }
        .year-section {
            border: 1px solid #e2e8f0; /* Light border for year sections */
            border-radius: 0.75rem;
            padding: 1.5rem;
            margin-bottom: 1.5rem;
            background-color: #f8fafc; /* Slightly off-white for year sections */
        }
        .course-input-group {
            display: flex;
            flex-wrap: wrap; /* Allow wrapping on smaller screens */
            gap: 1rem; /* Space between input fields */
            margin-bottom: 1rem;
            align-items: flex-end; /* Align items at the bottom */
        }
        .course-input-group > div {
            flex: 1; /* Allow inputs to grow */
            min-width: 150px; /* Minimum width for input fields */
        }
        .course-input-group input,
        .course-input-group select {
            width: 100%;
            padding: 0.75rem;
            border: 1px solid #cbd5e1; /* Light gray border */
            border-radius: 0.5rem;
            font-size: 1rem;
        }
        .course-input-group button {
            padding: 0.75rem 1.25rem;
            border-radius: 0.5rem;
            font-weight: 600;
            cursor: pointer;
            transition: background-color 0.2s ease-in-out;
        }
        .add-course-btn {
            background-color: #3b82f6; /* Blue */
            color: white;
        }
        .add-course-btn:hover {
            background-color: #2563eb; /* Darker blue on hover */
        }
        .remove-course-btn {
            background-color: #ef4444; /* Red */
            color: white;
            padding: 0.75rem 1rem; /* Adjust padding for delete button */
        }
        .remove-course-btn:hover {
            background-color: #dc2626; /* Darker red on hover */
        }
        .calculate-btn {
            background-color: #10b981; /* Green */
            color: white;
            padding: 1rem 2rem;
            border-radius: 0.75rem;
            font-size: 1.125rem;
            font-weight: 700;
            margin-top: 2rem;
            width: 100%; /* Full width button */
        }
        .calculate-btn:hover {
            background-color: #059669; /* Darker green on hover */
        }
        #gpaResult {
            margin-top: 2rem;
            padding: 1.5rem;
            background-color: #ecfdf5; /* Light green background for result */
            border: 1px solid #a7f3d0; /* Green border */
            border-radius: 0.75rem;
            font-size: 1.25rem;
            font-weight: 600;
            text-align: center;
            color: #047857; /* Dark green text */
        }
        @media (max-width: 768px) {
            .course-input-group {
                flex-direction: column; /* Stack inputs vertically on small screens */
                gap: 0.75rem;
            }
            .course-input-group > div {
                min-width: unset; /* Remove min-width constraint */
            }
        }
    </style>
</head>
<body class="bg-gray-100 flex items-center justify-center min-h-screen p-4">
    <div class="container bg-white p-8 rounded-2xl shadow-xl w-full max-w-4xl">
        <h1 class="text-4xl font-extrabold text-center text-gray-800 mb-8">4-Year GPA Calculator</h1>

        <div id="yearsContainer">
            </div>

        <button id="calculateOverallGPA" class="calculate-btn">
            Calculate Overall GPA
        </button>

        <div id="gpaResult" class="hidden">
            Your Overall GPA: <span id="overallGpaValue" class="font-bold"></span>
        </div>
    </div>

    <script>
        // Define the grading scale based on the provided image
        const GRADING_SCALE = {
            'A+': { range: [98, 100], Academic: 4.3, Honors: 4.945, AP: 5.375 },
            'A': { range: [92, 97], Academic: 4.0, Honors: 4.6, AP: 5.0 },
            'A-': { range: [90, 91], Academic: 3.7, Honors: 4.255, AP: 4.625 },
            'B+': { range: [86, 89], Academic: 3.3, Honors: 3.795, AP: 4.125 },
            'B': { range: [82, 85], Academic: 3.0, Honors: 3.45, AP: 3.75 },
            'B-': { range: [80, 81], Academic: 2.7, Honors: 3.105, AP: 3.375 },
            'C+': { range: [76, 79], Academic: 2.3, Honors: 2.645, AP: 2.875 },
            'C': { range: [72, 75], Academic: 2.0, Honors: 2.3, AP: 2.5 },
            'C-': { range: [70, 71], Academic: 1.7, Honors: 1.955, AP: 2.125 },
            'D+': { range: [66, 69], Academic: 1.3, Honors: 1.338, AP: 1.625 },
            'D': { range: [62, 65], Academic: 1.0, Honors: 1.15, AP: 1.25 },
            'D-': { range: [60, 61], Academic: 0.7, Honors: 0.805, AP: 0.875 },
            'F': { range: [0, 59], Academic: 0.0, Honors: 0.0, AP: 0.0 }
        };

        /**
         * Calculates GPA points for a given percentage grade and course type.
         * @param {number} percentageGrade - The percentage grade (0-100).
         * @param {string} courseType - The type of course ("Academic", "Honors", "AP").
         * @returns {number|null} The GPA points, or null if input is invalid.
         */
        function calculateGpaPoints(percentageGrade, courseType) {
            if (typeof percentageGrade !== 'number' || percentageGrade < 0 || percentageGrade > 100) {
                console.error("Invalid percentage grade:", percentageGrade);
                return null;
            }

            const normalizedCourseType = courseType.trim().toLowerCase();
            if (!['academic', 'honors', 'ap'].includes(normalizedCourseType)) {
                console.error("Invalid course type:", courseType);
                return null;
            }

            for (const letterGrade in GRADING_SCALE) {
                const gradeInfo = GRADING_SCALE[letterGrade];
                const [min, max] = gradeInfo.range;
                if (percentageGrade >= min && percentageGrade <= max) {
                    // Return the GPA points based on the normalized course type
                    if (normalizedCourseType === 'academic') return gradeInfo.Academic;
                    if (normalizedCourseType === 'honors') return gradeInfo.Honors;
                    if (normalizedCourseType === 'ap') return gradeInfo.AP;
                }
            }
            return null; // Should not happen if grade is within 0-100
        }

        const years = ["Freshman", "Sophomore", "Junior", "Senior"];
        const yearsContainer = document.getElementById('yearsContainer');

        // Function to create a new course input group
        function createCourseInputGroup(yearIndex) {
            const courseDiv = document.createElement('div');
            courseDiv.className = 'course-input-group';
            courseDiv.innerHTML = `
                <div>
                    <label for="courseName${yearIndex}" class="block text-sm font-medium text-gray-700 mb-1">Course Name</label>
                    <input type="text" placeholder="e.g., Algebra I" class="course-name-input">
                </div>
                <div>
                    <label for="grade${yearIndex}" class="block text-sm font-medium text-gray-700 mb-1">Grade (%)</label>
                    <input type="number" min="0" max="100" placeholder="e.g., 92" class="course-grade-input">
                </div>
                <div>
                    <label for="type${yearIndex}" class="block text-sm font-medium text-gray-700 mb-1">Course Type</label>
                    <select class="course-type-input">
                        <option value="Academic">Academic</option>
                        <option value="Honors">Honors</option>
                        <option value="AP">AP</option>
                    </select>
                </div>
                <button type="button" class="remove-course-btn">Remove</button>
            `;
            courseDiv.querySelector('.remove-course-btn').addEventListener('click', () => {
                courseDiv.remove();
            });
            return courseDiv;
        }

        // Initialize sections for each year
        years.forEach((year, index) => {
            const yearSection = document.createElement('div');
            yearSection.className = 'year-section';
            yearSection.innerHTML = `
                <h2 class="text-2xl font-semibold text-gray-700 mb-4">${year} Year</h2>
                <div id="coursesFor${year}" class="courses-list"></div>
                <button type="button" class="add-course-btn mt-4">Add Course for ${year}</button>
            `;
            yearsContainer.appendChild(yearSection);

            const coursesList = yearSection.querySelector(`#coursesFor${year}`);
            const addCourseBtn = yearSection.querySelector('.add-course-btn');

            // Add an initial course input field for each year
            coursesList.appendChild(createCourseInputGroup(index));

            addCourseBtn.addEventListener('click', () => {
                coursesList.appendChild(createCourseInputGroup(index));
            });
        });

        // Event listener for the overall GPA calculation button
        document.getElementById('calculateOverallGPA').addEventListener('click', () => {
            let totalGpaPoints = 0;
            let totalCourses = 0;
            let hasError = false;

            years.forEach((year, yearIndex) => {
                const coursesList = document.getElementById(`coursesFor${year}`);
                const courseInputGroups = coursesList.querySelectorAll('.course-input-group');

                courseInputGroups.forEach(group => {
                    const courseName = group.querySelector('.course-name-input').value.trim();
                    const gradeInput = group.querySelector('.course-grade-input').value;
                    const courseType = group.querySelector('.course-type-input').value;

                    if (courseName && gradeInput !== '') { // Only process if name and grade are provided
                        const grade = parseFloat(gradeInput);
                        if (isNaN(grade) || grade < 0 || grade > 100) {
                            alert(`Please enter a valid percentage grade (0-100) for a course in ${year} Year.`);
                            hasError = true;
                            return; // Skip this course but continue checking others
                        }

                        const gpa = calculateGpaPoints(grade, courseType);
                        if (gpa !== null) {
                            totalGpaPoints += gpa;
                            totalCourses += 1;
                        } else {
                            alert(`Error calculating GPA for a course in ${year} Year. Please check inputs.`);
                            hasError = true;
                        }
                    }
                });
            });

            const gpaResultDiv = document.getElementById('gpaResult');
            const overallGpaValueSpan = document.getElementById('overallGpaValue');

            if (hasError) {
                gpaResultDiv.classList.add('hidden');
                return; // Stop calculation if there was an error
            }

            if (totalCourses > 0) {
                const overallGpa = totalGpaPoints / totalCourses;
                overallGpaValueSpan.textContent = overallGpa.toFixed(3); // Display with 3 decimal places
                gpaResultDiv.classList.remove('hidden');
            } else {
                overallGpaValueSpan.textContent = "N/A";
                gpaResultDiv.classList.add('hidden');
                alert("Please add at least one course to calculate GPA.");
            }
        });

        // Custom alert function to replace window.alert
        function alert(message) {
            const existingModal = document.getElementById('customAlertModal');
            if (existingModal) existingModal.remove(); // Remove any previous modal

            const modal = document.createElement('div');
            modal.id = 'customAlertModal';
            modal.className = 'fixed inset-0 bg-gray-600 bg-opacity-75 flex items-center justify-center z-50';
            modal.innerHTML = `
                <div class="bg-white p-6 rounded-lg shadow-xl max-w-sm w-full text-center">
                    <p class="text-lg font-semibold text-gray-800 mb-4">${message}</p>
                    <button id="alertCloseBtn" class="px-4 py-2 bg-blue-500 text-white rounded hover:bg-blue-600 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-opacity-50">
                        OK
                    </button>
                </div>
            `;
            document.body.appendChild(modal);

            document.getElementById('alertCloseBtn').addEventListener('click', () => {
                modal.remove();
            });
        }
        // Override the default alert with our custom one
        window.alert = alert;

    </script>
</body>
</html>
