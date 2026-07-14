<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8"%>


<%@ page import="java.util.List, com.travelx.model.Property" %>
<%
    List<Property> properties = (List<Property>) request.getAttribute("properties");
    if (properties == null) properties = new java.util.ArrayList<>();
    request.setAttribute("pageTitle", "My Properties - TravelX");
%>
<%@ include file="includes/header.jsp" %>

<div class="container mt-4">
    <div class="d-flex justify-content-between align-items-center flex-wrap">
        <h2 class="section-title mb-0">My Properties</h2>
        <a href="<%= request.getContextPath() %>/add-property.jsp" class="btn btn-brand">+ List new property</a>
    </div>

    <% if (request.getParameter("msg") != null) { %>
        <div class="tx-alert success mt-3"><%= request.getParameter("msg") %></div>
    <% } %>

    <% if (properties.isEmpty()) { %>
        <div class="tx-alert info mt-3">You haven't listed any property yet. Click "List new property" to add one.</div>
    <% } else { %>
        <div class="row mt-3">
            <% for (Property p : properties) { %>
                <div class="col-lg-4 col-md-6">
                    <div class="property-card">
                        <div class="img-wrap"><img src="<%= p.getImageUrl() %>" alt="<%= p.getTitle() %>"></div>
                        <div class="body">
                            <h5><%= p.getTitle() %></h5>
                            <div class="loc"><%= p.getCity() %>, <%= p.getCountry() %></div>
                            <div class="price mb-3">₹<%= p.getPricePerNight() %> <small>/ night</small></div>
                            <div class="mt-auto d-flex gap-2">
                                <a href="<%= request.getContextPath() %>/ListingDetailsServlet?id=<%= p.getId() %>"
                                   class="btn btn-outline-secondary btn-sm flex-fill">View</a>
                                <a href="<%= request.getContextPath() %>/DeletePropertyServlet?id=<%= p.getId() %>"
                                   onclick="return confirm('Delete this property? This will also cancel all its bookings.')"
                                   class="btn btn-outline-danger btn-sm flex-fill">Delete</a>
                            </div>
                        </div>
                    </div>
                </div>
            <% } %>
        </div>
    <% } %>
</div>

<%@ include file="includes/footer.jsp" %>