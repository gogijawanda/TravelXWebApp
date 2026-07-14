package com.travelx.servlet;

import com.travelx.dao.UserDAO;
import com.travelx.model.User;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import jakarta.servlet.http.HttpSession;

import java.io.IOException;
import java.sql.SQLException;

@WebServlet("/UpdateProfileServlet")
public class UpdateProfileServlet extends HttpServlet {

    @Override
    protected void doPost(HttpServletRequest req, HttpServletResponse resp)
            throws ServletException, IOException {
        HttpSession session = req.getSession();
        User user = (User) session.getAttribute("user");
        String name = req.getParameter("name");
        String phone = req.getParameter("phone");
        String bio = req.getParameter("bio");

        try {
            UserDAO dao = new UserDAO();
            boolean ok = dao.updateProfile(user.getId(), name, phone, bio);
            if (ok) {
                user.setName(name);
                user.setPhone(phone);
                user.setBio(bio);
                session.setAttribute("user", user);
            }
            resp.sendRedirect("profile.jsp?msg=Profile+updated+successfully");
        } catch (SQLException e) {
            throw new ServletException(e);
        }
    }
}