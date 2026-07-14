package com.travelx.servlet;


import com.travelx.dao.UserDAO;
import com.travelx.model.User;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;

import java.io.IOException;
import java.sql.SQLException;

@WebServlet("/SignupServlet")
public class SignupServlet extends HttpServlet {

    @Override
    protected void doPost(HttpServletRequest req, HttpServletResponse resp)
            throws ServletException, IOException {

        String name = req.getParameter("name");
        String email = req.getParameter("email");
        String password = req.getParameter("password");
        String phone = req.getParameter("phone");

        if (name == null || email == null || password == null
                || name.isEmpty() || email.isEmpty() || password.isEmpty()) {
            req.setAttribute("error", "Please fill in all required fields.");
            req.getRequestDispatcher("signup.jsp").forward(req, resp);
            return;
        }

        try {
            UserDAO dao = new UserDAO();
            if (dao.emailExists(email)) {
                req.setAttribute("error", "An account with this email already exists.");
                req.getRequestDispatcher("signup.jsp").forward(req, resp);
                return;
            }
            User u = new User();
            u.setName(name);
            u.setEmail(email);
            u.setPassword(password);
            u.setPhone(phone);
            u.setBio("");
            int id = dao.register(u);
            if (id > 0) {
                resp.sendRedirect("login.jsp?msg=Account+created.+Please+log+in.");
            } else {
                req.setAttribute("error", "Signup failed. Please try again.");
                req.getRequestDispatcher("signup.jsp").forward(req, resp);
            }
        } catch (SQLException e) {
            throw new ServletException(e);
        }
    }
}