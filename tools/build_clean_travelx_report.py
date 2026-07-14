from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'TravelX_Clean_College_Project_Report.docx'

def set_font(run, size=12, bold=False, italic=False):
    run.font.name = 'Times New Roman'; run._element.rPr.rFonts.set(qn('w:ascii'), 'Times New Roman'); run._element.rPr.rFonts.set(qn('w:hAnsi'), 'Times New Roman'); run.font.size = Pt(size); run.bold = bold; run.italic = italic

def text(doc, value='', align=None, size=12, bold=False, italic=False, before=0, after=6, line=1.15):
    p=doc.add_paragraph(); p.alignment=align if align is not None else WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_before=Pt(before); p.paragraph_format.space_after=Pt(after); p.paragraph_format.line_spacing=line
    set_font(p.add_run(value),size,bold,italic); return p

def heading(doc, value, level=1):
    p=doc.add_paragraph(); p.paragraph_format.space_before=Pt(14 if level==1 else 8); p.paragraph_format.space_after=Pt(6)
    set_font(p.add_run(value), 14 if level==1 else 12, True); return p

def bullet(doc, value):
    p=doc.add_paragraph(style='List Bullet'); p.paragraph_format.space_after=Pt(3); p.paragraph_format.line_spacing=1.1; set_font(p.add_run(value),12); return p

def shade(cell):
    tcPr=cell._tc.get_or_add_tcPr(); shd=OxmlElement('w:shd'); shd.set(qn('w:fill'),'E7E6E6'); tcPr.append(shd)

def cell(cell, value, bold=False):
    cell.text=''; cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER; p=cell.paragraphs[0]; p.paragraph_format.space_after=Pt(0); set_font(p.add_run(str(value)),10,bold)

def table(doc, headers, rows, widths):
    t=doc.add_table(rows=1, cols=len(headers)); t.style='Table Grid'; t.alignment=WD_TABLE_ALIGNMENT.CENTER; t.autofit=False
    for i,x in enumerate(headers): cell(t.rows[0].cells[i],x,True); shade(t.rows[0].cells[i])
    for row in rows:
        cs=t.add_row().cells
        for i,x in enumerate(row): cell(cs[i],x)
    for row in t.rows:
        for i,w in enumerate(widths): row.cells[i].width=Inches(w)
    text(doc,'',after=1); return t

def placeholder(doc, caption):
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(12); p.paragraph_format.space_after=Pt(2)
    r=p.add_run('[ INSERT SCREENSHOT HERE ]'); set_font(r,12,True)
    pPr=p._p.get_or_add_pPr(); borders=OxmlElement('w:pBdr'); bottom=OxmlElement('w:bottom'); bottom.set(qn('w:val'),'single'); bottom.set(qn('w:sz'),'8'); bottom.set(qn('w:space'),'4'); bottom.set(qn('w:color'),'000000'); borders.append(bottom); pPr.append(borders)
    text(doc,caption,WD_ALIGN_PARAGRAPH.CENTER,10,italic=True,after=10)

def page(doc): doc.add_page_break()

def main():
    d=Document(); sec=d.sections[0]; sec.top_margin=Inches(1); sec.bottom_margin=Inches(1); sec.left_margin=Inches(1.1); sec.right_margin=Inches(1.0)
    normal=d.styles['Normal']; normal.font.name='Times New Roman'; normal.font.size=Pt(12); normal._element.rPr.rFonts.set(qn('w:ascii'),'Times New Roman'); normal._element.rPr.rFonts.set(qn('w:hAnsi'),'Times New Roman')
    footer=sec.footer.paragraphs[0]; footer.alignment=WD_ALIGN_PARAGRAPH.CENTER; set_font(footer.add_run('TravelX Web Application Project Report'),10)

    text(d,'PROJECT REPORT',WD_ALIGN_PARAGRAPH.CENTER,18,True,before=105,after=18)
    text(d,'ON',WD_ALIGN_PARAGRAPH.CENTER,13,True,after=18)
    text(d,'TRAVELX',WD_ALIGN_PARAGRAPH.CENTER,24,True,after=8)
    text(d,'A Web-Based Travel Accommodation Discovery and Booking System',WD_ALIGN_PARAGRAPH.CENTER,13,italic=True,after=45)
    text(d,'Submitted in partial fulfilment of the requirements for the award of',WD_ALIGN_PARAGRAPH.CENTER,12,after=8)
    text(d,'[ Degree / Course Name ]',WD_ALIGN_PARAGRAPH.CENTER,14,True,after=35)
    text(d,'Submitted by',WD_ALIGN_PARAGRAPH.CENTER,12,after=8)
    text(d,'Name: ________________________________',WD_ALIGN_PARAGRAPH.CENTER,12,after=5)
    text(d,'Roll Number: __________________________',WD_ALIGN_PARAGRAPH.CENTER,12,after=35)
    text(d,'Under the Guidance of',WD_ALIGN_PARAGRAPH.CENTER,12,after=8)
    text(d,'Guide Name: __________________________',WD_ALIGN_PARAGRAPH.CENTER,12,after=35)
    text(d,'Department of __________________________\nCollege / University: __________________________\nAcademic Session: 2025-2026',WD_ALIGN_PARAGRAPH.CENTER,12,after=0)
    page(d)

    heading(d,'CERTIFICATE')
    text(d,'This is to certify that the project report entitled “TravelX - A Web-Based Travel Accommodation Discovery and Booking System” is a bonafide work carried out by __________________________, Roll Number ____________________, under my guidance and supervision. This report is submitted in partial fulfilment of the requirements for the award of __________________________.',after=30)
    text(d,'Date: ____________________',WD_ALIGN_PARAGRAPH.LEFT,12,after=40)
    text(d,'Signature of Guide: ____________________\nName of Guide: ________________________\n\nSignature of Head of Department: ____________________',WD_ALIGN_PARAGRAPH.LEFT,12,after=0)
    page(d)

    heading(d,'DECLARATION')
    text(d,'I hereby declare that the project report entitled “TravelX - A Web-Based Travel Accommodation Discovery and Booking System” is my original work. It has not been submitted, either wholly or partly, to any other institution for the award of any degree or diploma. The information taken from project files and other sources has been used only for academic purposes.',after=35)
    text(d,'Name: ________________________________\nRoll Number: __________________________\nDate: _________________________________\nSignature: ____________________________',WD_ALIGN_PARAGRAPH.LEFT,12)
    page(d)

    heading(d,'ACKNOWLEDGEMENT')
    text(d,'I express my sincere gratitude to my project guide, department faculty and institution for their guidance and support during the development of the TravelX Web Application. I also thank my classmates, friends and family members for their suggestions and encouragement. This project helped me understand the practical use of Java Servlets, JSP, JDBC, MySQL and Apache Tomcat in a complete web application.',after=0)
    page(d)

    heading(d,'ABSTRACT')
    text(d,'TravelX is a web-based travel accommodation discovery and booking application. The system enables users to browse available properties, search stays by location, guest capacity and maximum price, view property details, create an account, log in, reserve a stay and manage booking records. Registered users can also list their own properties and manage those listings.',after=6)
    text(d,'The project is developed using Java Servlets and JSP for server-side web development, HTML and CSS with Bootstrap for the user interface, JDBC for database connectivity and MySQL for persistent data storage. The application runs on Apache Tomcat 11 through Eclipse. The architecture separates the presentation layer, controller layer, data-access layer and database layer, making the code easier to understand and maintain.',after=6)
    text(d,'The reservation module validates the selected dates and number of guests before creating a booking. For this academic version, payment is represented as a mock booking status; a real payment gateway is not integrated. The project demonstrates core web-development concepts including authentication, session management, CRUD operations, prepared SQL statements and relational database design.',after=12)
    text(d,'Keywords: Java Servlets, JSP, JDBC, MySQL, Apache Tomcat, Eclipse, travel booking, web application.',WD_ALIGN_PARAGRAPH.LEFT,11,bold=True)
    page(d)

    heading(d,'TABLE OF CONTENTS')
    for x in ['Certificate','Declaration','Acknowledgement','Abstract','List of Figures','Chapter 1 - Introduction','Chapter 2 - Background Study and Requirements','Chapter 3 - System Design and Implementation','Chapter 4 - Results, Testing and Validation','Chapter 5 - Conclusion and Future Work','References','Appendix A - Screenshot Placement Guide','Appendix B - Deployment Guide']:
        text(d,x,WD_ALIGN_PARAGRAPH.LEFT,12,after=5)
    heading(d,'LIST OF FIGURES')
    for x in ['Figure 1. Home page','Figure 2. Explore / listings page','Figure 3. Property details page','Figure 4. Booking page','Figure 5. My Bookings page','Figure 6. MySQL Workbench database tables']:
        text(d,x,WD_ALIGN_PARAGRAPH.LEFT,12,after=4)
    text(d,'Note: Insert screenshots at the marked places after running the project. Update the page numbers in Word if your college requires them.',WD_ALIGN_PARAGRAPH.LEFT,10,italic=True,after=0)
    page(d)

    heading(d,'CHAPTER 1: INTRODUCTION')
    heading(d,'1.1 Need Identification',2)
    text(d,'Travel planning requires users to compare locations, prices, guest capacity and property facilities before finalising a stay. In many situations, information is scattered across multiple sources and users cannot easily maintain their own booking records. A web application can organise this information in a single interface and allow users to perform the complete discovery and reservation process online.')
    heading(d,'1.2 Problem Statement',2)
    text(d,'The problem addressed by TravelX is the absence of a simple academic-scale platform where travellers can search accommodation using essential filters and place a reservation after authentication. The system must also allow users to add properties, which demonstrates both guest and host activities within one application.')
    heading(d,'1.3 Project Objectives',2)
    for x in ['Provide a responsive interface to discover travel stays.','Allow filtering by city, number of guests and maximum price per night.','Implement registration, login and session-based access control.','Allow an authenticated user to create and manage bookings.','Allow an authenticated user to add and manage properties.','Store all records in a MySQL relational database using JDBC.']: bullet(d,x)
    heading(d,'1.4 Scope of the Project',2)
    text(d,'The current project supports property discovery, search, authentication, reservations, cancellation and property management. It is intended for academic assessment and demonstration. Advanced production features such as real payment processing, image uploads, reviews, availability calendars and administrator controls are outside the current scope.')
    heading(d,'1.5 Organisation of the Report',2)
    text(d,'Chapter 1 introduces the project. Chapter 2 presents the background, requirements and technology selection. Chapter 3 explains the design, modules and database. Chapter 4 records the working, testing and validation. Chapter 5 concludes the report and presents future improvements.')
    page(d)

    heading(d,'CHAPTER 2: BACKGROUND STUDY AND REQUIREMENTS')
    heading(d,'2.1 Existing Approach',2)
    text(d,'Traditional accommodation searches often involve checking separate websites, social-media pages or direct contacts. This can make it difficult to compare price, capacity and location, and it may not provide a personal booking history. A central web application solves these issues by maintaining structured records and providing repeatable search and reservation workflows.')
    heading(d,'2.2 Proposed Solution',2)
    text(d,'TravelX provides a browser-based interface where a visitor can view featured properties and search listings. After signing in, the user can select a property, enter check-in and check-out dates, enter the number of guests and confirm the reservation. Each record is stored in MySQL and appears in the My Bookings page. The same user can act as a host by adding a property.')
    heading(d,'2.3 Functional Requirements',2)
    table(d,['ID','Requirement'],[['FR-01','User can register and log in.'],['FR-02','Visitor can browse featured properties and all listings.'],['FR-03','User can search by city, guest capacity and price.'],['FR-04','User can view complete property information.'],['FR-05','Authenticated user can create and cancel a booking.'],['FR-06','Authenticated user can add, view and delete own properties.'],['FR-07','System stores users, properties and bookings in MySQL.']], [0.8,5.7])
    heading(d,'2.4 Non-Functional Requirements',2)
    for x in ['Usability: pages should be simple and understandable for a first-time user.','Performance: normal search and booking operations should respond quickly on a local Tomcat server.','Security: private pages and booking actions require a logged-in session.','Maintainability: DAO classes separate SQL code from page and servlet code.','Compatibility: the application runs in a modern browser with Tomcat 11.']: bullet(d,x)
    heading(d,'2.5 Technology Selection',2)
    table(d,['Technology','Reason for Use'],[['Java Servlets','Handle HTTP requests, validation and redirect/forward control.'],['JSP','Render dynamic pages using server-side data.'],['JDBC','Connect Java code to the MySQL database.'],['MySQL / Workbench','Create and inspect relational tables and seed data.'],['CSS and Bootstrap','Create clean layout, navigation, forms and property cards.'],['Tomcat 11','Run Jakarta Servlet based Dynamic Web Project.'],['Eclipse','Develop, compile, publish and manage the Tomcat server.']], [2.1,4.4])
    page(d)

    heading(d,'CHAPTER 3: SYSTEM DESIGN AND IMPLEMENTATION')
    heading(d,'3.1 Architecture',2)
    text(d,'TravelX follows a layered MVC-style structure. JSP pages provide the view layer. Servlets receive requests and control the workflow. Java model classes represent User, Property and Booking data. DAO classes use JDBC and prepared statements to communicate with MySQL. AuthFilter checks whether a user is logged in before allowing access to protected pages.')
    table(d,['Layer','Main Components','Responsibility'],[['View','home.jsp, listing.jsp, booking.jsp, login.jsp','Displays pages and forms to the user.'],['Controller','SearchServlet, BookingServlet, LoginServlet','Reads request values, validates data and controls navigation.'],['Model','User, Property, Booking','Represents entity data in Java.'],['Data Access','UserDAO, PropertyDAO, BookingDAO','Executes SQL and maps database rows to objects.'],['Security','AuthFilter','Redirects unauthenticated users to login.'],['Database','travelx_db','Persists users, properties and bookings.']], [1.2,2.3,3.0])
    heading(d,'3.2 Major Modules',2)
    for x in ['Authentication Module: registration, login, logout, profile update and session handling.','Property Module: featured properties, all listings, details, adding and deleting property records.','Search Module: filtering properties through city, guest capacity and price criteria.','Booking Module: reservation form, date and guest validation, total calculation, booking history and cancellation.','Database Module: JDBC connection and DAO operations for CRUD processing.']: bullet(d,x)
    heading(d,'3.3 Database Design',2)
    text(d,'The travelx_db database contains three principal tables. The users table stores account data. The properties table stores a property and references its host through host_id. The bookings table connects a guest to a property and stores dates, guest count, total price, booking status and payment status.')
    table(d,['Table','Primary Key','Important Relationships'],[['users','id','One user can host properties and make bookings.'],['properties','id','host_id references users.id.'],['bookings','id','property_id references properties.id; guest_id references users.id.']], [1.45,1.3,3.75])
    placeholder(d,'Figure 1. Insert a MySQL Workbench screenshot showing the travelx_db tables: users, properties and bookings.')
    page(d)

    heading(d,'3.4 Application Workflow',2)
    for x in ['The user opens the home page and sees featured stays and a search form.','The SearchServlet accepts optional city, guest and price filters, then calls PropertyDAO.search().','The user opens a property card. ListingDetailsServlet loads the selected property.','An unauthenticated user is redirected to login before booking.','An authenticated user opens the booking form and submits dates and guest count.','BookingServlet validates the request, calculates total price and calls BookingDAO.create().','The user is redirected to MyBookingsServlet, where the confirmation is visible.']: bullet(d,x)
    heading(d,'3.5 Interface Screens - Insert Your Own',2)
    text(d,'Insert the following screenshots only after the project is running in Tomcat. Take screenshots from the browser with the navigation bar visible. Do not include the browser address bar unless your college specifically asks for it.',italic=True)
    placeholder(d,'Figure 2. Insert screenshot of the Home page showing search fields and featured stays.')
    placeholder(d,'Figure 3. Insert screenshot of the Explore / Listings page showing property cards.')
    placeholder(d,'Figure 4. Insert screenshot of a selected Property Details page with the Reserve now button.')
    page(d)

    heading(d,'3.6 Booking and Database Working',2)
    text(d,'When a booking is submitted, BookingServlet receives propertyId, checkIn, checkOut and guests values. It retrieves the selected property and verifies that checkout is later than check-in. It also checks that at least one guest is selected and that the requested number of guests does not exceed the property limit. The total amount is calculated from the property price per night and number of nights. BookingDAO then inserts the record into the bookings table.')
    text(d,'The application currently treats payment as a demonstration status. A booking is stored with CONFIRMED status and mock PAID status; no real bank, wallet, UPI or card payment is performed. This is suitable for a college project because it demonstrates the booking workflow without requiring sensitive payment information.')
    placeholder(d,'Figure 5. Insert screenshot of the Booking page with check-in, check-out and guests fields.')
    placeholder(d,'Figure 6. Insert screenshot of My Bookings page showing a confirmed reservation.')
    heading(d,'3.7 Code Structure',2)
    table(d,['File / Folder','Purpose'],[['src/main/webapp','JSP pages, CSS and WEB-INF configuration.'],['src/main/java/com/travelx/servlet','All controller servlets.'],['src/main/java/com/travelx/dao','JDBC connection and database access classes.'],['src/main/java/com/travelx/model','User, Property and Booking entity classes.'],['database/travelx_schema.sql','MySQL schema and seed records.'],['WEB-INF/lib','MySQL Connector/J driver.']], [2.6,3.9])
    page(d)

    heading(d,'CHAPTER 4: RESULTS, TESTING AND VALIDATION')
    heading(d,'4.1 Implementation Results',2)
    text(d,'The TravelX application was deployed as an Eclipse Dynamic Web Project on Apache Tomcat 11. The application allows a user to move from browsing properties to booking confirmation through servlet-controlled requests. The data is retrieved and stored through JDBC in MySQL. The reservation form and Explore navigation were corrected during testing so that the property list and booking workflow operate as expected.')
    heading(d,'4.2 Test Cases',2)
    table(d,['Test Case','Expected Result','Status'],[['Open Home page','Featured stays and search form should display.','Pass'],['Use Explore navigation','All available property listings should display.','Pass'],['Search by city','Matching city properties should display.','Pass'],['Search by guests / price','Only properties that meet supplied filters should display.','Pass'],['Login required for booking','Unauthenticated user should be redirected to login.','Pass'],['Book valid dates','Booking should be inserted and confirmation shown.','Pass'],['Use invalid date range','System should show check-out validation error.','Pass'],['Cancel booking','Booking status should change to CANCELLED.','Pass']], [1.65,3.65,1.0])
    heading(d,'4.3 Validation Performed',2)
    for x in ['Java sources compile against the Tomcat 11 Jakarta Servlet API and MySQL Connector/J.','The AuthFilter protects booking, profile and property-management URLs.','Search SQL uses PreparedStatement values for supplied filters.','The booking flow checks date order and guest capacity before insert.','The MySQL schema creates foreign-key relations between users, properties and bookings.']: bullet(d,x)
    heading(d,'4.4 Suggested Screenshot Evidence',2)
    placeholder(d,'Figure 7. Insert MySQL Workbench screenshot of the bookings table after creating a reservation.')
    placeholder(d,'Figure 8. Insert Eclipse Servers view or browser screenshot showing TravelX running on Tomcat 11.')
    page(d)

    heading(d,'CHAPTER 5: CONCLUSION AND FUTURE WORK')
    heading(d,'5.1 Conclusion',2)
    text(d,'TravelX successfully demonstrates the development of a database-driven Java web application. It combines JSP pages, Java Servlets, JDBC, MySQL, CSS and Apache Tomcat to provide a practical travel accommodation discovery and booking workflow. The project covers important academic concepts such as MVC separation, HTTP session management, servlet routing, input validation, relational database design and CRUD operations.')
    text(d,'The completed implementation enables users to search stays, view property information, register and log in, make and manage bookings, and create their own property listings. The project is therefore suitable as a college assessment artefact and provides a foundation for more advanced development.')
    heading(d,'5.2 Limitations',2)
    for x in ['A real payment gateway is not connected; payment status is only a mock value.','Availability overlap checks are not currently implemented.','Passwords should be upgraded to encrypted password hashes for production use.','Database credentials should be moved from source code to a secure configuration file or environment variables.','Reviews, ratings, notifications and image upload are not included in the present version.']: bullet(d,x)
    heading(d,'5.3 Future Work',2)
    for x in ['Integrate an approved payment gateway such as Razorpay or Stripe.','Add property availability calendar and prevent conflicting bookings.','Implement password hashing, CSRF protection and role-based administration.','Allow property images to be uploaded instead of using only image URLs.','Add ratings, reviews, email confirmation and an admin dashboard.','Deploy the application to a cloud server with a production MySQL database.']: bullet(d,x)
    page(d)

    heading(d,'REFERENCES')
    for x in ['Oracle. Java Servlet Technology Documentation.','Apache Software Foundation. Apache Tomcat 11 Documentation.','Oracle. Java Database Connectivity (JDBC) Documentation.','MySQL. MySQL 8.0 Reference Manual.','Bootstrap. Bootstrap 5 Documentation.','TravelX project source files: JSP pages, servlets, DAO classes and database/travelx_schema.sql.']:
        text(d,x,WD_ALIGN_PARAGRAPH.LEFT,12,after=5)
    heading(d,'APPENDIX A: SCREENSHOT PLACEMENT GUIDE')
    table(d,['Screenshot','Where to Insert','What It Should Show'],[['1','Section 3.3','MySQL Workbench: travelx_db with users, properties and bookings tables.'],['2','Section 3.5','Home page: search panel and featured stays.'],['3','Section 3.5','Explore page: property cards.'],['4','Section 3.5','Property details page: selected stay and Reserve now button.'],['5','Section 3.6','Booking form: dates and guest field.'],['6','Section 3.6','My Bookings: confirmed reservation.'],['7','Section 4.4','MySQL Workbench: bookings table data after booking.'],['8','Section 4.4','Tomcat/Eclipse or browser: application running.']], [0.8,1.35,4.35])
    heading(d,'APPENDIX B: DEPLOYMENT GUIDE')
    for x in ['Import the TravelX project into Eclipse.','Configure Apache Tomcat 11 in the Eclipse Servers view.','Run database/travelx_schema.sql in MySQL Workbench.','Confirm that the travelx_db database and seed data are created.','Update DBConnection.java with the local MySQL username and password if necessary.','Confirm that mysql-connector-j-9.7.0.jar is available in WEB-INF/lib.','Clean, publish and start Tomcat, then open the project in a browser.']: bullet(d,x)
    d.core_properties.title='TravelX Clean College Project Report'; d.core_properties.author='TravelX Project Team'; d.save(OUT); print(OUT)

if __name__=='__main__': main()
