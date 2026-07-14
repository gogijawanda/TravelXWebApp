<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8"%>


<%@ page import="com.travelx.model.User" %>
<%
    User u = (User) session.getAttribute("user");
    if (u == null) { response.sendRedirect("login.jsp"); return; }
    request.setAttribute("pageTitle", "My Profile - TravelX");
%>
<%@ include file="includes/header.jsp" %>

<div class="container mt-4">
    <h2 class="section-title">My Profile</h2>

    <% if (request.getParameter("msg") != null) { %>
        <div class="tx-alert success"><%= request.getParameter("msg") %></div>
    <% } %>

    <div class="row">
        <div class="col-lg-4 mb-3">
            <div class="info-box text-center">
                <div style="width:100px; height:100px; border-radius:50%;
                            background: var(--brand-primary); color:#fff;
                            display:flex; align-items:center; justify-content:center;
                            font-size:40px; font-weight:800; margin: 0 auto 12px;">
                    <%= u.getName().substring(0,1).toUpperCase() %>
                </div>
                <h4 class="mb-1"><%= u.getName() %></h4>
                <p class="text-muted mb-2"><%= u.getEmail() %></p>
                <% if (u.getPhone() != null && !u.getPhone().isEmpty()) { %>
                    <p class="text-muted mb-0">📞 <%= u.getPhone() %></p>
                <% } %>
            </div>

            <div class="info-box mt-3">
                <h6>Quick actions</h6>
                <a href="<%= request.getContextPath() %>/MyBookingsServlet" class="d-block mb-2">→ My bookings</a>
                <a href="<%= request.getContextPath() %>/MyPropertiesServlet" class="d-block mb-2">→ My listed properties</a>
                <a href="<%= request.getContextPath() %>/add-property.jsp" class="d-block mb-2">→ List a new property</a>
                <a href="<%= request.getContextPath() %>/LogoutServlet" class="d-block text-danger">→ Logout</a>
            </div>
        </div>

        <div class="col-lg-8">
            <div class="info-box">
                <h4>Update your details</h4>
                <form action="<%= request.getContextPath() %>/UpdateProfileServlet" method="post">
                    <div class="mb-3">
                        <label class="form-label">Full name</label>
                        <input type="text" name="name" class="form-control" value="<%= u.getName() %>" required>
                    </div>
                    <div class="mb-3">
                        <label class="form-label">Email (cannot change)</label>
                        <input type="email" class="form-control" value="<%= u.getEmail() %>" disabled>
                    </div>
                    <div class="mb-3">
                        <label class="form-label">Phone</label>
                        <input type="tel" name="phone" class="form-control" value="<%= u.getPhone() == null ? "" : u.getPhone() %>">
                    </div>
                    <div class="mb-3">
                        <label class="form-label">Bio</label>
                        <textarea name="bio" rows="3" class="form-control" placeholder="Tell others about yourself..."><%= u.getBio() == null ? "" : u.getBio() %></textarea>
                    </div>
                    <button type="submit" class="btn btn-brand">Save changes</button>
                </form>
            </div>
        </div>
    </div>
</div>

<%@ include file="includes/footer.jsp" %>