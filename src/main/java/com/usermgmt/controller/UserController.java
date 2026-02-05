package com.usermgmt.controller;

import com.usermgmt.dto.UserResponse;
import com.usermgmt.dto.UserUpdateRequest;
import com.usermgmt.entity.User;
import com.usermgmt.service.UserService;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import io.swagger.v3.oas.annotations.responses.ApiResponse;
import io.swagger.v3.oas.annotations.responses.ApiResponses;
import io.swagger.v3.oas.annotations.security.SecurityRequirement;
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
@Tag(name = "User Management", description = "User CRUD operations")
@SecurityRequirement(name = "bearerAuth")
public class UserController {

    private static final Logger logger = LoggerFactory.getLogger(UserController.class);

    @Autowired
    private UserService userService;

    @Operation(summary = "Get user details", description = "Get user by ID, username, or current authenticated user")
    @ApiResponses(value = {
            @ApiResponse(responseCode = "200", description = "User found"),
            @ApiResponse(responseCode = "404", description = "User not found"),
            @ApiResponse(responseCode = "401", description = "Unauthorized")
    })
    @GetMapping("/getUser")
    public ResponseEntity<UserResponse> getUser(
            @RequestParam(required = false) Long id,
            @RequestParam(required = false) String username) {

        logger.info("=== GET /api/users/getUser - START ===");
        logger.info("Parameters - id: {}, username: {}", id, username);

        try {
            User user;

            if (id == null && username == null) {
                // If no parameters provided, get current authenticated user
                Authentication authentication = SecurityContextHolder.getContext().getAuthentication();
                logger.info("No parameters provided, getting authenticated user");
                logger.info("Authentication: {}", authentication != null ? authentication.getName() : "null");

                if (authentication == null || authentication.getName() == null || authentication.getName().equals("anonymousUser")) {
                    logger.error("Authentication not found or anonymous user");
                    throw new RuntimeException("Please provide id or username parameter, or authenticate to get your own user");
                }

                user = userService.getUserByUsername(authentication.getName());
            } else {
                // Get user by id or username
                logger.info("Getting user by id or username");
                user = userService.getUser(id, username);
            }

            UserResponse userResponse = new UserResponse(user);
            logger.info("User retrieved successfully - ID: {}, Username: {}", user.getId(), user.getUsername());
            logger.info("=== GET /api/users/getUser - END ===");
            return ResponseEntity.ok(userResponse);
        } catch (Exception e) {
            logger.error("ERROR in getUser - Exception: {}", e.getClass().getSimpleName());
            logger.error("ERROR message: {}", e.getMessage());
            logger.error("ERROR stack trace:", e);
            throw e;
        }
    }

    @Operation(summary = "Update user", description = "Update user details by ID or current authenticated user")
    @ApiResponses(value = {
            @ApiResponse(responseCode = "200", description = "User updated successfully"),
            @ApiResponse(responseCode = "404", description = "User not found"),
            @ApiResponse(responseCode = "409", description = "Email already exists"),
            @ApiResponse(responseCode = "401", description = "Unauthorized")
    })
    @PutMapping("/updateUser")
    public ResponseEntity<UserResponse> updateUser(
            @RequestParam(required = false) Long id,
            @Valid @RequestBody UserUpdateRequest updateRequest) {

        logger.info("=== PUT /api/users/updateUser - START ===");
        logger.info("Parameters - id: {}", id);
        logger.info("Update Request - firstName: {}, lastName: {}, email: {}, phoneNumber: {}",
                updateRequest.getFirstName(), updateRequest.getLastName(),
                updateRequest.getEmail(), updateRequest.getPhoneNumber());

        try {
            Long userId;

            if (id == null) {
                // If no id provided, update current authenticated usernpm
                Authentication authentication = SecurityContextHolder.getContext().getAuthentication();
                logger.info("No id provided, updating authenticated user");
                logger.info("Authentication: {}", authentication != null ? authentication.getName() : "null");

                if (authentication == null || authentication.getName() == null || authentication.getName().equals("anonymousUser")) {
                    logger.error("Authentication not found or anonymous user");
                    throw new RuntimeException("Please provide id parameter to update a user");
                }

                User user = userService.getUserByUsername(authentication.getName());
                userId = user.getId();
            } else {
                // Update user by provided id
                logger.info("Updating user with id: {}", id);
                userId = id;
            }

            User updatedUser = userService.updateUser(userId, updateRequest);
            UserResponse userResponse = new UserResponse(updatedUser);

            logger.info("User updated successfully - ID: {}, Username: {}", updatedUser.getId(), updatedUser.getUsername());
            logger.info("=== PUT /api/users/updateUser - END ===");
            return ResponseEntity.ok(userResponse);
        } catch (Exception e) {
            logger.error("ERROR in updateUser - Exception: {}", e.getClass().getSimpleName());
            logger.error("ERROR message: {}", e.getMessage());
            logger.error("ERROR stack trace:", e);
            throw e;
        }
    }

    @Operation(summary = "Delete user (Admin only)", description = "Admin can delete other users (but not themselves)")
    @ApiResponses(value = {
            @ApiResponse(responseCode = "200", description = "User deleted successfully"),
            @ApiResponse(responseCode = "403", description = "Access denied - Admin only or trying to delete self"),
            @ApiResponse(responseCode = "404", description = "User not found"),
            @ApiResponse(responseCode = "401", description = "Unauthorized"),
            @ApiResponse(responseCode = "400", description = "Bad request - ID required")
    })
    @PreAuthorize("hasRole('ADMIN')")
    @DeleteMapping("/deleteUser")
    public ResponseEntity<Map<String, String>> deleteUser(@RequestParam Long id) {

        logger.info("=== DELETE /api/users/deleteUser - START ===");
        logger.info("Parameters - id: {}", id);

        try {
            // Get current admin user
            Authentication authentication = SecurityContextHolder.getContext().getAuthentication();
            User currentAdmin = userService.getUserByUsername(authentication.getName());

            logger.info("Admin {} attempting to delete user with id: {}", currentAdmin.getUsername(), id);

            // Prevent admin from deleting themselves
            if (currentAdmin.getId().equals(id)) {
                logger.error("Admin attempted to delete themselves - DENIED");
                Map<String, String> errorResponse = new HashMap<>();
                errorResponse.put("error", "Admins cannot delete their own account");
                return ResponseEntity.status(403).body(errorResponse);
            }

            // Delete the specified user
            userService.deleteUser(id);

            Map<String, String> response = new HashMap<>();
            response.put("message", "User account deleted successfully");

            logger.info("User deleted successfully - ID: {}", id);
            logger.info("=== DELETE /api/users/deleteUser - END ===");
            return ResponseEntity.ok(response);
        } catch (Exception e) {
            logger.error("ERROR in deleteUser - Exception: {}", e.getClass().getSimpleName());
            logger.error("ERROR message: {}", e.getMessage());
            logger.error("ERROR stack trace:", e);
            throw e;
        }
    }


    @Operation(summary = "Delete own account", description = "Any user can delete their own account")
    @ApiResponses(value = {
            @ApiResponse(responseCode = "200", description = "Account deleted successfully"),
            @ApiResponse(responseCode = "404", description = "User not found"),
            @ApiResponse(responseCode = "401", description = "Unauthorized")
    })
    @DeleteMapping("/deleteMyAccount")
    public ResponseEntity<Map<String, String>> deleteMyAccount() {
        logger.info("=== DELETE /api/users/deleteMyAccount - START ===");

        try {
            // Get current authenticated user
            Authentication authentication = SecurityContextHolder.getContext().getAuthentication();
            logger.info("Deleting account for authenticated user: {}", authentication != null ? authentication.getName() : "null");

            if (authentication == null || authentication.getName() == null || authentication.getName().equals("anonymousUser")) {
                logger.error("Authentication not found or anonymous user");
                throw new RuntimeException("User not authenticated");
            }

            User user = userService.getUserByUsername(authentication.getName());
            logger.info("Found user to delete - ID: {}, Username: {}", user.getId(), user.getUsername());

            userService.deleteUser(user.getId());

            Map<String, String> response = new HashMap<>();
            response.put("message", "Account deleted successfully");

            logger.info("Account deleted successfully for user: {}", authentication.getName());
            logger.info("=== DELETE /api/users/deleteMyAccount - END ===");
            return ResponseEntity.ok(response);
        } catch (Exception e) {
            logger.error("ERROR in deleteMyAccount - Exception: {}", e.getClass().getSimpleName());
            logger.error("ERROR message: {}", e.getMessage());
            logger.error("ERROR stack trace:", e);
            throw e;
        }
    }

    @Operation(summary = "Get all users", description = "Retrieve a list of all users")
    @ApiResponses(value = {
            @ApiResponse(responseCode = "200", description = "Users retrieved successfully"),
            @ApiResponse(responseCode = "401", description = "Unauthorized")
    })
    @GetMapping("/getAllUsers")
    public ResponseEntity<List<UserResponse>> getAllUsers() {
        logger.info("=== GET /api/users/getAllUsers - START ===");

        try {
            List<User> users = userService.getAllUsers();
            List<UserResponse> response = users.stream()
                    .map(UserResponse::new)
                    .toList();

            logger.info("Retrieved {} users successfully", users.size());
            logger.info("=== GET /api/users/getAllUsers - END ===");
            return ResponseEntity.ok(response);
        } catch (Exception e) {
            logger.error("ERROR in getAllUsers - Exception: {}", e.getClass().getSimpleName());
            logger.error("ERROR message: {}", e.getMessage());
            logger.error("ERROR stack trace:", e);
            throw e;
        }
    }
}
