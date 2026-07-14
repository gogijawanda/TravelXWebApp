<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8"%>


<% request.setAttribute("pageTitle", "Sign up - TravelX"); %>
<%@ include file="includes/header.jsp" %>

<div class="auth-wrap">
    <div class="auth-card">
        <h2>Create your account</h2>
        <p class="sub">Join travelX to book stays and list your own property.</p>

        <% if (request.getAttribute("error") != null) { %>
            <div class="tx-alert error"><%= request.getAttribute("error") %></div>
        <% } %>

        <form action="<%= request.getContextPath() %>/SignupServlet" method="post">
            <div class="mb-3">
                <label class="form-label">Full name</label>
                <input type="text" name="name" class="form-control" required>
            </div>
            <div class="mb-3">
                <label class="form-label">Email</label>
                <input type="email" name="email" class="form-control" required>
            </div>
            <div class="mb-3">
                <label class="form-label">Phone</label>
                <input type="tel" name="phone" class="form-control">
            </div>
            <div class="mb-3">
                <label class="form-label">Password</label>
                <input type="password" name="password" class="form-control" required minlength="4">
            </div>
            <button type="submit" class="btn btn-brand w-100">Create account</button>
        </form>

        <p class="text-center mt-3 mb-0" style="font-size:14px;">
            Already have an account? <a href="<%= request.getContextPath() %>/login.jsp">Log in</a>
        </p>
    </div>
</div>

<%@ include file="includes/footer.jsp" %>
