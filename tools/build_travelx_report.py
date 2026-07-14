from pathlib import Path
from datetime import date
from PIL import Image, ImageDraw, ImageFont
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'TravelX_Web_Application_Project_Report.docx'
ASSETS = ROOT / 'report_assets'
ASSETS.mkdir(exist_ok=True)

def font(size=22, mono=False):
    candidates = ([r'C:\Windows\Fonts\consola.ttf', r'C:\Windows\Fonts\cour.ttf'] if mono else
                  [r'C:\Windows\Fonts\arial.ttf', r'C:\Windows\Fonts\calibri.ttf'])
    for name in candidates:
        if Path(name).exists(): return ImageFont.truetype(name, size)
    return ImageFont.load_default()

def draw_ui(path):
    im = Image.new('L', (1400, 850), 'white'); d = ImageDraw.Draw(im)
    b = font(24); h = font(42); s = font(20)
    d.rectangle((20,20,1380,830), outline='black', width=3)
    d.rectangle((20,20,1380,100), outline='black', width=2)
    d.text((55,42), 'travelX', font=h, fill='black')
    d.text((770,52), 'Home    Explore    My Bookings    Logout', font=b, fill='black')
    d.rectangle((20,100,1380,390), fill=245, outline='black', width=2)
    d.text((90,150), 'Find your next unforgettable stay', font=font(40), fill='black')
    d.text((90,215), 'Search by city, number of guests and maximum nightly price.', font=b, fill='black')
    for x, label in [(90,'City'),(435,'Guests'),(730,'Max price')]:
        d.rectangle((x,280,x+280,340), outline='black', width=2); d.text((x+12,297),label,font=s,fill='black')
    d.rectangle((1030,280,1220,340), fill=230, outline='black', width=2); d.text((1070,297),'Search',font=s,fill='black')
    d.text((70,440),'Featured Stays',font=font(30),fill='black')
    for x, title, city in [(70,'Cozy Mountain Cabin','Manali'),(490,'Riverside Wooden Villa','Rishikesh'),(910,'Beachfront Apartment','Goa')]:
        d.rectangle((x,500,x+350,775),outline='black',width=2); d.rectangle((x,500,x+350,640),fill=235,outline='black')
        d.text((x+20,660),title,font=b,fill='black'); d.text((x+20,700),city+' | 2 beds | 4 guests',font=s,fill='black'); d.text((x+20,735),'Rs. 2500 / night',font=s,fill='black')
    im.save(path)

def draw_code(path, title, text):
    lines = text.strip().splitlines(); w=1500; line_h=28; h=max(360, 85+line_h*(len(lines)+2))
    im=Image.new('L',(w,h),'white'); d=ImageDraw.Draw(im); mf=font(19,True); tf=font(25)
    d.rectangle((0,0,w-1,h-1),outline='black',width=2); d.rectangle((0,0,w,52),fill=235,outline='black')
    d.text((18,12),title,font=tf,fill='black')
    for i,line in enumerate(lines,1):
        y=65+(i-1)*line_h; d.text((18,y),f'{i:>2}',font=mf,fill=90); d.text((78,y),line,font=mf,fill='black')
    im.save(path)

def shade(cell, value='E6E6E6'):
    tcPr=cell._tc.get_or_add_tcPr(); shd=OxmlElement('w:shd'); shd.set(qn('w:fill'),value); tcPr.append(shd)

def set_cell(cell, text, bold=False):
    cell.text=''; p=cell.paragraphs[0]; p.paragraph_format.space_after=Pt(0); r=p.add_run(str(text)); r.bold=bold; r.font.name='Arial'; r.font.size=Pt(9.5); cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER

def table(doc, headers, rows, widths):
    t=doc.add_table(rows=1, cols=len(headers)); t.style='Table Grid'; t.alignment=WD_TABLE_ALIGNMENT.LEFT; t.autofit=False
    for i,h in enumerate(headers): set_cell(t.rows[0].cells[i],h,True); shade(t.rows[0].cells[i])
    for row in rows:
        cells=t.add_row().cells
        for i,v in enumerate(row): set_cell(cells[i],v)
    for row in t.rows:
        for i,w in enumerate(widths): row.cells[i].width=Inches(w)
    doc.add_paragraph().paragraph_format.space_after=Pt(2)
    return t

def add_code(doc, img, caption):
    doc.add_picture(str(img), width=Inches(6.35)); p=doc.add_paragraph(caption); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.runs[0].italic=True; p.runs[0].font.size=Pt(9)

def add_heading(doc, text, level=1): doc.add_heading(text, level=level)
def add_para(doc, text, boldlead=None):
    p=doc.add_paragraph(); p.paragraph_format.space_after=Pt(6); p.paragraph_format.line_spacing=1.1
    if boldlead and text.startswith(boldlead): p.add_run(boldlead).bold=True; p.add_run(text[len(boldlead):])
    else: p.add_run(text)
    return p
def bullets(doc, items):
    for x in items: doc.add_paragraph(x, style='List Bullet')

def page_break(doc): doc.add_page_break()

def main():
    ui=ASSETS/'travelx_home_layout.png'; draw_ui(ui)
    booking=ASSETS/'booking_servlet.png'; draw_code(booking,'BookingServlet.java - reservation logic', '''int propertyId = Integer.parseInt(req.getParameter("propertyId"));
LocalDate ci = LocalDate.parse(req.getParameter("checkIn"));
LocalDate co = LocalDate.parse(req.getParameter("checkOut"));
int guests = Integer.parseInt(req.getParameter("guests"));

long nights = ChronoUnit.DAYS.between(ci, co);
if (nights <= 0) {
    req.setAttribute("error", "Check-out must be after check-in.");
    req.getRequestDispatcher("booking.jsp").forward(req, resp);
    return;
}
BigDecimal total = p.getPricePerNight().multiply(BigDecimal.valueOf(nights));
int id = new BookingDAO().create(b);''')
    dao=ASSETS/'property_dao.png'; draw_code(dao,'PropertyDAO.java - safe filtered search', '''StringBuilder sql = new StringBuilder(
    "SELECT p.*, u.name AS host_name FROM properties p " +
    "JOIN users u ON p.host_id = u.id WHERE 1=1 ");
if (city != null && !city.trim().isEmpty()) {
    sql.append("AND LOWER(p.city) LIKE ? ");
    params.add("%" + city.trim().toLowerCase() + "%");
}
if (maxPrice != null) { sql.append("AND p.price_per_night <= ? "); }
if (guests != null && guests > 0) { sql.append("AND p.max_guests >= ? "); }
PreparedStatement ps = con.prepareStatement(sql.toString());''')
    schema=ASSETS/'database_schema.png'; draw_code(schema,'travelx_schema.sql - bookings table', '''CREATE TABLE bookings (
    id INT AUTO_INCREMENT PRIMARY KEY,
    property_id INT NOT NULL,
    guest_id INT NOT NULL,
    check_in DATE NOT NULL,
    check_out DATE NOT NULL,
    guests INT DEFAULT 1,
    total_price DECIMAL(10,2) NOT NULL,
    status VARCHAR(20) DEFAULT 'CONFIRMED',
    payment_status VARCHAR(20) DEFAULT 'PAID',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (property_id) REFERENCES properties(id),
    FOREIGN KEY (guest_id) REFERENCES users(id)
);''')

    doc=Document(); sec=doc.sections[0]; sec.top_margin=Inches(1); sec.bottom_margin=Inches(1); sec.left_margin=Inches(1); sec.right_margin=Inches(1)
    styles=doc.styles; styles['Normal'].font.name='Arial'; styles['Normal'].font.size=Pt(11); styles['Normal'].paragraph_format.space_after=Pt(6); styles['Normal'].paragraph_format.line_spacing=1.1
    for n,size in [('Heading 1',16),('Heading 2',13),('Heading 3',12)]:
        styles[n].font.name='Arial'; styles[n].font.size=Pt(size); styles[n].font.color.rgb=None; styles[n].font.bold=True; styles[n].paragraph_format.space_before=Pt(12); styles[n].paragraph_format.space_after=Pt(6)
    footer=sec.footer.paragraphs[0]; footer.alignment=WD_ALIGN_PARAGRAPH.CENTER; footer.add_run('TravelX Web Application - College Project Report')

    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(120)
    r=p.add_run('TRAVELX WEB APPLICATION'); r.bold=True; r.font.name='Arial'; r.font.size=Pt(24)
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; r=p.add_run('Project Report'); r.font.name='Arial'; r.font.size=Pt(16)
    for text in ['Submitted in partial fulfilment of college assessment requirements','Technology: Java Servlets, JSP, JDBC, MySQL, CSS and Apache Tomcat 11','Prepared by: ______________________________','Roll No.: _________________________________','Department / College: ______________________','Academic Year: 2026']:
        p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(10); p.add_run(text)
    page_break(doc)

    add_heading(doc,'Certificate',1); add_para(doc,'This is to certify that the project report titled “TravelX Web Application” is submitted as part of the academic assessment. The project demonstrates a database-driven travel accommodation booking system developed using Java web technologies.');
    doc.add_paragraph('\n\nSignature of Guide: ____________________\n\nSignature of Student: ____________________')
    page_break(doc)
    add_heading(doc,'Abstract',1); add_para(doc,'TravelX is a web-based accommodation discovery and reservation application. It allows visitors to browse stays, search properties by city, guest capacity and price, view property details, register and log in, reserve a stay, review bookings, cancel a booking and list properties as a host. The application follows a Java web architecture using JSP pages for presentation, servlets for request processing, JDBC for database access and MySQL for persistent storage. Apache Tomcat 11 is used as the application server.');
    add_heading(doc,'Objectives',1); bullets(doc,['Provide a simple interface for discovering travel stays.','Implement secure session-based access to booking and host functions.','Store users, properties and bookings in a relational MySQL database.','Demonstrate CRUD operations through JDBC and Java servlets.','Provide an assessment-ready example of a complete Java web application.'])
    add_heading(doc,'Table of Contents',1); bullets(doc,['Introduction and problem statement','Requirements and technology stack','System architecture and modules','Working of the application','Database design and JDBC operations','Implementation excerpts','Testing and results','Limitations and future scope','Conclusion'])
    page_break(doc)

    add_heading(doc,'1. Introduction',1); add_para(doc,'Finding suitable accommodation involves comparing location, capacity, price and available facilities. TravelX addresses this need by presenting travel properties in a structured web interface and giving authenticated users a direct reservation workflow. The project is intended as an academic demonstration of server-side Java web development and database integration.');
    add_heading(doc,'1.1 Scope',2); bullets(doc,['Guest functions: sign up, login, browse, search, reserve, view and cancel bookings.','Host functions: add a property, view owned properties and delete a property.','Data functions: persist and retrieve application records using MySQL.','Administration boundary: there is no separate administrator role in the current project.'])
    add_heading(doc,'2. Requirements and Technology Stack',1)
    table(doc,['Layer','Technology','Purpose'],[['Presentation','JSP, HTML, CSS, Bootstrap CDN','Pages, forms and responsive interface'],['Controller','Java Servlets (Jakarta Servlet API)','Receives requests, validates input and forwards/redirects'],['Business / Data','DAO classes and JDBC','Executes SQL statements and maps rows to models'],['Database','MySQL / MySQL Workbench','Stores user, property and booking records'],['Server','Apache Tomcat 11','Deploys and runs the Dynamic Web Project'],['IDE','Eclipse','Builds, publishes and manages the Tomcat server']], [1.25,1.75,3.25])
    page_break(doc)

    add_heading(doc,'3. System Architecture',1); add_para(doc,'TravelX uses a Model-View-Controller style arrangement. JSP files act as the view, servlets act as controllers, Java model classes represent application data and DAO classes encapsulate database queries. The authentication filter protects URLs that require an active session.');
    table(doc,['Component','Representative files','Responsibility'],[['View','home.jsp, listing.jsp, booking.jsp','Display forms, listings and booking pages'],['Controller','SearchServlet, BookingServlet, LoginServlet','Handle HTTP requests and navigation'],['Model','User.java, Property.java, Booking.java','Represent application entities'],['DAO','UserDAO, PropertyDAO, BookingDAO','Perform JDBC database operations'],['Filter','AuthFilter.java','Blocks unauthenticated access to restricted pages']], [1.1,2.6,2.55])
    add_heading(doc,'3.1 Main Request Flow',2); bullets(doc,['The browser requests a JSP page or servlet URL.','A servlet reads request parameters and obtains a JDBC connection through DBConnection.','The DAO executes prepared SQL statements against MySQL.','The servlet places results in request attributes and forwards to a JSP, or redirects after a successful action.','The JSP renders the response for the user.'])
    add_picture_para=doc.add_paragraph(); add_picture_para.alignment=WD_ALIGN_PARAGRAPH.CENTER; add_picture_para.add_run('Browser -> Servlet / Filter -> DAO (JDBC) -> MySQL -> JSP Response').bold=True
    page_break(doc)

    add_heading(doc,'4. User Interface and Project Screenshots',1); add_para(doc,'The following black-and-white implementation view documents the structure of the Home page. It is based on the implemented home.jsp and CSS layout. The live project is deployed through Eclipse on Tomcat 11.'); doc.add_picture(str(ui),width=Inches(6.35)); p=doc.add_paragraph('Figure 1. TravelX home page implementation layout.'); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.runs[0].italic=True
    add_heading(doc,'4.1 Navigation',2); add_para(doc,'The navigation bar provides Home, Explore, My Bookings, My Properties, profile and logout links according to the session state. The Explore link opens the listing page; individual property cards open the property details page.');
    add_heading(doc,'5. Working of the Application',1)
    table(doc,['Step','User action','System action / result'],[['1','Open Home page','Shows search controls and featured stays.'],['2','Search by city, guests or price','SearchServlet calls PropertyDAO.search and forwards results to listing.jsp.'],['3','Choose a property','ListingDetailsServlet fetches the selected property by id.'],['4','Click Reserve now','BookingServlet loads booking.jsp for the selected property.'],['5','Enter dates and guests','Client-side constraints and server-side validation check the input.'],['6','Confirm reservation','BookingDAO inserts the booking and My Bookings displays it.'],['7','Cancel a booking','CancelBookingServlet updates booking status to CANCELLED.']], [0.45,2.0,3.8])
    page_break(doc)

    add_heading(doc,'6. Reservation Module',1); add_para(doc,'The reservation module validates that checkout is after check-in, at least one guest is selected and the requested number of guests does not exceed the property capacity. The total amount is calculated as nightly price multiplied by the number of nights. In this college-project version, the payment status is mock data; no real payment gateway is called.'); add_code(doc,booking,'Figure 2. Booking validation and reservation creation excerpt.');
    add_heading(doc,'7. Search and Property Module',1); add_para(doc,'Search parameters are optional. The DAO builds a SQL query with only the selected filters, then uses PreparedStatement parameters. This approach avoids concatenating user-entered values directly into SQL commands.'); add_code(doc,dao,'Figure 3. Property search JDBC excerpt.');
    page_break(doc)

    add_heading(doc,'8. Database Design',1); add_para(doc,'The MySQL database is named travelx_db. The schema creates three main tables: users, properties and bookings. A property belongs to a host (user), and a booking belongs to both a property and a guest (user). Foreign-key constraints protect these relationships.');
    table(doc,['Table','Key fields','Purpose'],[['users','id, name, email, password','Stores registered user details and profile information.'],['properties','id, host_id, title, city, price_per_night','Stores accommodation listings created by users.'],['bookings','id, property_id, guest_id, dates, total_price, status','Stores reservations, payment status and cancellation state.']], [1.25,2.5,2.5])
    add_heading(doc,'8.1 Entity Relationship Summary',2); add_para(doc,'One user can create many properties. One user can make many bookings. One property can have many bookings. The bookings table links guests to properties through property_id and guest_id.');
    add_code(doc,schema,'Figure 4. MySQL bookings table definition.');
    add_heading(doc,'8.2 Database Operations',2); bullets(doc,['INSERT: user registration, property creation and booking creation.','SELECT: login, featured properties, filtered search, property details and booking history.','UPDATE: profile changes and booking cancellation status.','DELETE: property deletion by its host.'])
    page_break(doc)

    add_heading(doc,'9. Authentication and Authorization',1); add_para(doc,'LoginServlet verifies credentials through UserDAO and stores the authenticated User object in the HTTP session. AuthFilter protects private JSP pages and servlet actions including booking, property management, profile update and cancellation. If no user exists in the session, the filter redirects the request to login.jsp.');
    add_heading(doc,'10. Testing and Results',1)
    table(doc,['Test case','Expected result','Observed result'],[['Open Home page','Featured stays and search form are displayed.','Passed after database setup.'],['Explore navigation','All available listings are displayed.','Passed after direct listing.jsp navigation update.'],['Filter search','Results match city, guests and maximum price.','Passed through SearchServlet and PropertyDAO.search.'],['Reserve valid stay','Booking is saved and confirmation page is shown.','Passed after booking form and validation update.'],['Invalid dates','System rejects checkout date before/equal to check-in.','Passed with validation message.'],['Cancel booking','Booking status changes to CANCELLED.','Passed through CancelBookingServlet.']], [1.6,2.45,2.2])
    add_para(doc,'Build verification: Java servlet sources were compiled against the Tomcat 11 Jakarta Servlet API and MySQL connector with no compilation errors during the final project check.')
    add_heading(doc,'11. Limitations',1); bullets(doc,['Passwords are stored as plain text in the current academic implementation; production systems must use salted password hashing.','Database connection credentials are currently stored in source code and should move to environment configuration.','No availability calendar or date-overlap prevention is currently implemented.','Payment is a mock status only; there is no real payment-gateway integration.','Cancellation uses a GET request; production systems should use a protected POST request with CSRF protection.'])
    add_heading(doc,'12. Future Enhancements',1); bullets(doc,['Integrate a real payment gateway such as Razorpay or Stripe after receiving project approval.','Add property availability checks and prevent overlapping reservations.','Use BCrypt password hashing and role-based authorization.','Add image upload, reviews, ratings, email confirmation and an administrator dashboard.','Externalize database configuration and add unit/integration tests.'])
    page_break(doc)
    add_heading(doc,'13. Conclusion',1); add_para(doc,'TravelX demonstrates a complete Java web application workflow from presentation layer to database persistence. It provides accommodation discovery, search, authentication, property management and reservation management in a single project. The project successfully applies JSP, servlets, JDBC and MySQL concepts while remaining suitable for further extension into a production-style travel booking platform.');
    add_heading(doc,'Appendix A: Project File Overview',1)
    table(doc,['Location','Examples'],[['src/main/webapp','home.jsp, listing.jsp, listing-details.jsp, booking.jsp, login.jsp'],['src/main/java/com/travelx/servlet','BookingServlet, SearchServlet, LoginServlet, AddPropertyServlet'],['src/main/java/com/travelx/dao','DBConnection, UserDAO, PropertyDAO, BookingDAO'],['database','travelx_schema.sql'],['src/main/webapp/WEB-INF','web.xml and MySQL connector JAR']], [2.7,3.55])
    add_heading(doc,'Appendix B: Deployment Instructions',1); bullets(doc,['Import the project into Eclipse as an existing Dynamic Web Project.','Configure Apache Tomcat 11 in the Servers view.','Run database/travelx_schema.sql in MySQL Workbench and verify the travelx_db database.','Update DBConnection.java with local MySQL credentials if necessary.','Add the MySQL connector JAR to WEB-INF/lib and publish the project to Tomcat.','Open the deployed application URL from Eclipse or the browser.'])
    doc.core_properties.title='TravelX Web Application Project Report'; doc.core_properties.author='TravelX Project Team'; doc.save(OUT)
    print(OUT)

if __name__=='__main__': main()
