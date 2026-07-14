<%@ page import="com.travelx.model.User" %>
<%
    User currentUser = (User) session.getAttribute("user");
    String ctx = request.getContextPath();
%>
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title><%= (request.getAttribute("pageTitle") != null) ? request.getAttribute("pageTitle") : "TravelX - Discover Amazing Stays" %></title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="<%= ctx %>/css/style.css">
</head>
<body>

<nav class="tx-navbar">
    <div class="container d-flex flex-wrap align-items-center justify-content-between">
        <a href="<%= ctx %>/home.jsp" class="brand">travel<span>X</span></a>
        <div class="d-flex align-items-center flex-wrap">
            <a href="<%= ctx %>/home.jsp" class="nav-item">Home</a>
            <a href="<%= ctx %>/listing.jsp" class="nav-item">Explore</a>
            <% if (currentUser != null) { %>
                <a href="<%= ctx %>/MyBookingsServlet" class="nav-item">My Bookings</a>
                <a href="<%= ctx %>/MyPropertiesServlet" class="nav-item">My Properties</a>
                <a href="<%= ctx %>/add-property.jsp" class="btn btn-brand btn-sm ms-2">+ List Property</a>
                <a href="<%= ctx %>/profile.jsp" class="nav-item ms-2">Hi, <%= currentUser.getName().split(" ")[0] %></a>
                <a href="<%= ctx %>/LogoutServlet" class="nav-item">Logout</a>
            <% } else { %>
                <a href="<%= ctx %>/login.jsp" class="nav-item">Login</a>
                <a href="<%= ctx %>/signup.jsp" class="btn btn-brand btn-sm ms-2">Sign Up</a>
            <% } %>
        </div>
    </div>
</nav>
