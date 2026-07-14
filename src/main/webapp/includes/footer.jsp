<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8"%>


<footer class="tx-footer">
    <div class="container">
        <div class="row">
            <div class="col-md-4 mb-3">
                <h6>travelX</h6>
                <p style="font-size:14px;">Discover unique stays and unforgettable travel experiences around the world.</p>
            </div>
            <div class="col-md-2 mb-3">
                <h6>Explore</h6>
                <a href="<%= request.getContextPath() %>/listing.jsp">All Listings</a>
                <a href="<%= request.getContextPath() %>/home.jsp">Search</a>
            </div>
            <div class="col-md-3 mb-3">
                <h6>Host</h6>
                <a href="<%= request.getContextPath() %>/add-property.jsp">List a Property</a>
                <a href="<%= request.getContextPath() %>/MyPropertiesServlet">My Properties</a>
            </div>
            <div class="col-md-3 mb-3">
                <h6>Contact</h6>
                <a href="mailto:hello@travelx.com">hello@travelx.com</a>
                <a href="tel:+919999999999">+91 99999 99999</a>
            </div>
        </div>
        <div class="copy">&copy; 2026 travelX. Built for college project by students.</div>
    </div>
</footer>
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
