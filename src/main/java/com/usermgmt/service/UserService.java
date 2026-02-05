package com.usermgmt.service;

import com.usermgmt.dto.SignupRequest;
import com.usermgmt.dto.UserUpdateRequest;
import com.usermgmt.entity.User;
import com.usermgmt.exception.UserAlreadyExistsException;
import com.usermgmt.exception.UserNotFoundException;
import com.usermgmt.repository.UserRepository;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;

@Service
public class UserService {

    private static final Logger logger = LoggerFactory.getLogger(UserService.class);

    @Autowired
    private UserRepository userRepository;

    @Autowired
    private PasswordEncoder passwordEncoder;

    @Transactional
    public User registerUser(SignupRequest signupRequest) {
        if (userRepository.existsByUsername(signupRequest.getUsername())) {
            throw new UserAlreadyExistsException("Username already exists: " + signupRequest.getUsername());
        }

        if (userRepository.existsByEmail(signupRequest.getEmail())) {
            throw new UserAlreadyExistsException("Email already exists: " + signupRequest.getEmail());
        }

        User user = new User();
        user.setUsername(signupRequest.getUsername());
        user.setEmail(signupRequest.getEmail());
        user.setPassword(passwordEncoder.encode(signupRequest.getPassword()));
        user.setFirstName(signupRequest.getFirstName());
        user.setLastName(signupRequest.getLastName());
        user.setPhoneNumber(signupRequest.getPhoneNumber());

        return userRepository.save(user);
    }

    @Transactional
    public User updateUser(Long userId, UserUpdateRequest updateRequest) {
        logger.info("SERVICE: Updating user with id: {}", userId);
        logger.info("SERVICE: Update data - firstName: {}, lastName: {}, email: {}, phoneNumber: {}",
                updateRequest.getFirstName(), updateRequest.getLastName(),
                updateRequest.getEmail(), updateRequest.getPhoneNumber());

        User user = userRepository.findById(userId)
                .orElseThrow(() -> new UserNotFoundException("User not found with id: " + userId));

        logger.info("SERVICE: Current user - Username: {}, Email: {}", user.getUsername(), user.getEmail());

        if (updateRequest.getEmail() != null && !updateRequest.getEmail().equals(user.getEmail())) {
            logger.info("SERVICE: Email change requested from {} to {}", user.getEmail(), updateRequest.getEmail());
            if (userRepository.existsByEmail(updateRequest.getEmail())) {
                logger.error("SERVICE: Email already exists: {}", updateRequest.getEmail());
                throw new UserAlreadyExistsException("Email already exists: " + updateRequest.getEmail());
            }
            user.setEmail(updateRequest.getEmail());
        }

        if (updateRequest.getFirstName() != null) {
            logger.info("SERVICE: Updating firstName to: {}", updateRequest.getFirstName());
            user.setFirstName(updateRequest.getFirstName());
        }

        if (updateRequest.getLastName() != null) {
            logger.info("SERVICE: Updating lastName to: {}", updateRequest.getLastName());
            user.setLastName(updateRequest.getLastName());
        }

        if (updateRequest.getPhoneNumber() != null) {
            logger.info("SERVICE: Updating phoneNumber to: {}", updateRequest.getPhoneNumber());
            user.setPhoneNumber(updateRequest.getPhoneNumber());
        }

        User savedUser = userRepository.save(user);
        logger.info("SERVICE: User updated successfully - ID: {}", savedUser.getId());
        return savedUser;
    }

    public User getUserById(Long userId) {
        logger.info("SERVICE: Getting user by id: {}", userId);
        User user = userRepository.findById(userId)
                .orElseThrow(() -> new UserNotFoundException("User not found with id: " + userId));
        logger.info("SERVICE: User found - Username: {}", user.getUsername());
        return user;
    }

    public User getUserByUsername(String username) {
        logger.info("SERVICE: Getting user by username: {}", username);
        User user = userRepository.findByUsername(username)
                .orElseThrow(() -> new UserNotFoundException("User not found with username: " + username));
        logger.info("SERVICE: User found - ID: {}", user.getId());
        return user;
    }

    public List<User> getAllUsers() {
        logger.info("SERVICE: Getting all users");
        List<User> users = userRepository.findAll();
        logger.info("SERVICE: Found {} users", users.size());
        return users;
    }

    public User getUser(Long userId, String username) {
        logger.info("SERVICE: Getting user - userId: {}, username: {}", userId, username);
        if (userId != null) {
            return getUserById(userId);
        } else if (username != null) {
            return getUserByUsername(username);
        } else {
            logger.error("SERVICE: Neither userId nor username provided");
            throw new IllegalArgumentException("Either userId or username must be provided");
        }
    }

    @Transactional
    public void deleteUser(Long userId) {
        logger.info("SERVICE: Deleting user with id: {}", userId);
        User user = userRepository.findById(userId)
                .orElseThrow(() -> new UserNotFoundException("User not found with id: " + userId));
        logger.info("SERVICE: User found - Username: {}, Email: {}", user.getUsername(), user.getEmail());
        userRepository.delete(user);
        logger.info("SERVICE: User deleted successfully - ID: {}", userId);
    }

}
