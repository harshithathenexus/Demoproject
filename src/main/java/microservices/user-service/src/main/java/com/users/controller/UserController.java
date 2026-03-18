package com.users.controller;

import com.users.dto.UserResponse;
import com.users.dto.UserUpdateRequest;
import com.users.entity.User;
import com.users.service.UserService;
import jakarta.validation.Valid;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.security.access.prepost.PreAuthorize;
import org.springframework.security.core.Authentication;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.web.bind.annotation.*;

import java.util.HashMap;
import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api/users")
public class UserController {

    private static final Logger logger = LoggerFactory.getLogger(UserController.class);

    @Autowired
    private UserService userService;

    @GetMapping("/getUser")
    public ResponseEntity<UserResponse> getUser(
            @RequestParam(required = false) Long id,
            @RequestParam(required = false) String username) {
        logger.info("GET /api/users/getUser - id: {}, username: {}", id, username);
        User user;
        if (id == null && username == null) {
            Authentication auth = SecurityContextHolder.getContext().getAuthentication();
            user = userService.getUserByUsername(auth.getName());
        } else {
            user = userService.getUser(id, username);
        }
        return ResponseEntity.ok(new UserResponse(user));
    }

    @GetMapping("/getAllUsers")
    public ResponseEntity<List<UserResponse>> getAllUsers() {
        logger.info("GET /api/users/getAllUsers");
        List<UserResponse> response = userService.getAllUsers().stream()
                .map(UserResponse::new)
                .toList();
        return ResponseEntity.ok(response);
    }

    @PutMapping("/updateUser")
    public ResponseEntity<UserResponse> updateUser(
            @RequestParam(required = false) Long id,
            @Valid @RequestBody UserUpdateRequest request) {
        logger.info("PUT /api/users/updateUser - id: {}", id);
        Long userId;
        if (id == null) {
            Authentication auth = SecurityContextHolder.getContext().getAuthentication();
            userId = userService.getUserByUsername(auth.getName()).getId();
        } else {
            userId = id;
        }
        return ResponseEntity.ok(new UserResponse(userService.updateUser(userId, request)));
    }

    @PreAuthorize("hasRole('ADMIN')")
    @DeleteMapping("/deleteUser")
    public ResponseEntity<Map<String, String>> deleteUser(@RequestParam Long id) {
        logger.info("DELETE /api/users/deleteUser - id: {}", id);
        Authentication auth = SecurityContextHolder.getContext().getAuthentication();
        User currentAdmin = userService.getUserByUsername(auth.getName());
        if (currentAdmin.getId().equals(id)) {
            Map<String, String> error = new HashMap<>();
            error.put("error", "Admins cannot delete their own account");
            return ResponseEntity.status(403).body(error);
        }
        userService.deleteUser(id);
        Map<String, String> response = new HashMap<>();
        response.put("message", "User account deleted successfully");
        return ResponseEntity.ok(response);
    }

    @DeleteMapping("/deleteMyAccount")
    public ResponseEntity<Map<String, String>> deleteMyAccount() {
        logger.info("DELETE /api/users/deleteMyAccount");
        Authentication auth = SecurityContextHolder.getContext().getAuthentication();
        User user = userService.getUserByUsername(auth.getName());
        userService.deleteUser(user.getId());
        Map<String, String> response = new HashMap<>();
        response.put("message", "Account deleted successfully");
        return ResponseEntity.ok(response);
    }
}
